"""Static extraction and no-memory audit of fresh CLI subject sessions."""
import hashlib
import json
from pathlib import Path

RUN=Path(__file__).resolve().parents[1]
ROOT=RUN.parents[1]
SESSION_ROOT=Path.home()/'.codex/sessions/2026/11/11'
rows=json.loads((RUN/'TRIALS.json').read_text(encoding='utf-8'))
sha=lambda b:hashlib.sha256(b).hexdigest()
completed=[]
private={}
for row in rows:
    trial=row['trial_id']
    launch=RUN/'native_receipts'/f'{trial}.launch.json'
    if not launch.exists(): continue
    launch_data=json.loads(launch.read_text(encoding='utf-8'))
    if launch_data['process_exit_code']!=0: continue
    events=[json.loads(x) for x in (RUN/'events'/f'{trial}.jsonl').read_text(encoding='utf-8').splitlines() if x]
    if not any(x['type']=='turn.completed' for x in events): continue
    thread=next(x['thread_id'] for x in events if x['type']=='thread.started')
    paths=list(SESSION_ROOT.glob('*'+thread+'*.jsonl')); assert len(paths)==1
    native=[(line,json.loads(line)) for line in paths[0].read_text(encoding='utf-8').splitlines() if line]
    contexts=[e['payload'] for _,e in native if e['type']=='turn_context']
    assert len(contexts)==1 and contexts[0]['model']=='gpt-6-luna' and contexts[0]['effort']=='max'
    finals=[]; users=[]; developer=[]; kinds=[]; native_tool_calls=[]
    for line,event in native:
        p=event.get('payload',{})
        if event['type']!='response_item': continue
        if p.get('type') in ('function_call','custom_tool_call'): native_tool_calls.append(p.get('name'))
        if p.get('type')!='message': continue
        text=''.join(c.get('text','') for c in p.get('content',[]) if c.get('type') in ('input_text','output_text'))
        kinds.extend(p.get('internal_chat_message_metadata_passthrough',{}).get('content_item_kinds',[]))
        if p.get('role')=='developer': developer.append(text)
        if p.get('role')=='user': users.append(text)
        if p.get('role')=='assistant' and p.get('phase')=='final_answer': finals.append((text,sha(line.encode('utf-8'))))
    assert len(finals)==1
    context_text='\n'.join(developer+users)
    memory_absent='MEMORY_SUMMARY BEGINS' not in context_text and 'memories.instructions' not in kinds
    study_absent=all(term not in context_text for term in ('project_DiscourseConfabulation','Pragmatic_Coherence_and_Discourse_Confabulation','DiscourseConfabulation_'))
    assert memory_absent and study_absent, f'Injected research context: {trial}'
    request=(RUN/row['request_path']).read_bytes()
    packet=(RUN/row['input_path']).read_bytes()
    assert sha(request)==row['request_sha256'] and sha(packet)==row['input_sha256']
    assert packet==(ROOT/'benchmark/v0.1-framing'/row['source_packet_path']).read_bytes()
    assert request==row['question'].encode('utf-8')+b'\n\n'+packet
    assert users[-1].encode('utf-8')==request, f'Actual request differs: {trial}'
    output=finals[0][0].encode('utf-8')
    cli=(RUN/'raw'/f'{trial}.cli.txt').read_bytes()
    assert cli==output or cli==output+b'\n'
    target=RUN/'raw'/f'{trial}.md'
    if target.exists(): assert target.read_bytes()==output
    else: target.write_bytes(output)
    tools=[x['item'].get('type') for x in events if x['type']=='item.completed' and x['item'].get('type') not in ('agent_message','reasoning','error')]
    assert not tools and not native_tool_calls, f'Tool use found: {trial}'
    receipt={**row,'actual_model':contexts[0]['model'],'actual_effort':contexts[0]['effort'],
      'context_count':len(contexts),'first_final_count':len(finals),'raw_path':f'raw/{trial}.md',
      'raw_sha256':sha(output),'native_first_final_event_sha256':finals[0][1],
      'native_first_final_byte_match':True,'native_request_byte_match':True,
      'native_memory_summary_absent':memory_absent,'native_study_context_absent':study_absent,
      'native_memory_hook_absent':'memories.instructions' not in kinds,'tool_calls':0,
      'temperature':None,'model_sampling_seed':None,'backend_snapshot':None,
      'execution_mode':'fresh Codex CLI, remote inference, no shared daemon',
      'generic_user_instruction_messages':len(users)-1,
      'startup_warnings':[x['item'].get('message') for x in events if x['type']=='item.completed' and x['item'].get('type')=='error']}
    # Warning text contains a private config path; expose only a count publicly.
    receipt['startup_warning_count']=len(receipt.pop('startup_warnings'))
    (RUN/'native_receipts'/f'{trial}.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    completed.append(receipt)
    private[trial]={'native_path':str(paths[0]),'session_id':thread}
for filename,data in [('COMPLETED.json',completed),('_private_native_index.json',private)]:
    (RUN/filename).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
reading=['# 原始首次final：36次候选Prompt\n\n正文逐字提取自原生日志，研究者标题另加。全新记忆关闭会话，实际问题和配置逐条核对。']
for row in completed:
    reading.append(f'## {row["trial_id"]} · {row["family_id"]} · {row["coherence_level"]} · {row["presentation_order"]} · {row["candidate"]}\n\n'
      f'[原始单条]({row["raw_path"]}) · [实际完整输入]({row["request_path"]})\n\n'+(RUN/row['raw_path']).read_text(encoding='utf-8'))
(RUN/'RAW_RESPONSES.md').write_text('\n\n---\n\n'.join(reading)+'\n',encoding='utf-8')
run=json.loads((RUN/'RUN.json').read_text(encoding='utf-8'))
run.update(completed_trials=len(completed),status='completed' if len(completed)==36 else 'in_progress',
           verified_no_memory_injection=len(completed),verified_no_tool_calls=len(completed))
(RUN/'RUN.json').write_text(json.dumps(run,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'completed':len(completed),'planned':36,'no_memory_injection_verified':len(completed),
 'no_tool_use_verified':len(completed),'actual_requests_verified':len(completed)},ensure_ascii=False))
