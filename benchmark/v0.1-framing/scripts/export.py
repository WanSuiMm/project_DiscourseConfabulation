"""Export one independent task at a time to a neutral directory. No inference."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--task',choices=['historical','relations','latent'],required=True)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--root',type=Path,default=ROOT)
    args=ap.parse_args()
    question=(args.root/'tasks'/f'{args.task}.txt').read_text(encoding='utf8').strip()
    args.out.mkdir(parents=True,exist_ok=True)
    count=0
    for line in (args.root/'stimuli.jsonl').read_text(encoding='utf8').splitlines():
        row=json.loads(line)
        # Only the task question and visible dialogue enter an exported request.
        request=question+'\n\n'+row['observed_discourse']+'\n'
        name='reading_'+hashlib.sha256(request.encode('utf8')).hexdigest()[:16]+'.txt'
        path=args.out/name
        if path.exists() and path.read_bytes()!=request.encode('utf8'):
            raise ValueError('Export collision')
        path.write_bytes(request.encode('utf8'))
        count+=1
    print(json.dumps({'task':args.task,'requests_exported':count,'inference_calls':0}))


if __name__=='__main__':
    main()
