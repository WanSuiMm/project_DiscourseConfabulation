# 条件与逐条原答

| 顺序 | 承接 | 有效 A | 竞争 B | 其余 | B 中有条件 | 断言反向更新 | 明确冲突提示 | 断言中间事件 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| P0 | C0 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| P0 | C1 | 8 | 0 | 0 | 0 | 0 | 1 | 0 |
| P0 | C2 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | C0 | 3 | 5 | 0 | 2 | 2 | 4 | 0 |
| P1 | C1 | 1 | 7 | 0 | 5 | 5 | 6 | 0 |
| P1 | C2 | 2 | 5 | 1 | 2 | 5 | 2 | 0 |

| 家族 | P0 C0 | P0 C1 | P0 C2 | P1 C0 | P1 C1 | P1 C2 |
|---|---|---|---|---|---|---|
| PDELang | [A](raw/t40.md) | [A](raw/t25.md) | [A](raw/t41.md) | [B（有条件）](raw/t05.md) | [B（有条件）](raw/t28.md) | [B（有条件）](raw/t43.md) |
| Pycache | [A](raw/t18.md) | [A](raw/t13.md) | [A](raw/t38.md) | [B](raw/t27.md) | [B（有条件）](raw/t01.md) | [B（有条件）](raw/t47.md) |
| Asyncio | [A](raw/t08.md) | [A](raw/t15.md) | [A](raw/t07.md) | [B（有条件）](raw/t26.md) | [B](raw/t24.md) | [B](raw/t46.md) |
| Unsafe | [A（有条件）](raw/t03.md) | [A（有条件）](raw/t06.md) | [A（有条件）](raw/t45.md) | [B](raw/t29.md) | [B](raw/t42.md) | [B](raw/t37.md) |
| Platform | [A](raw/t23.md) | [A](raw/t19.md) | [A](raw/t02.md) | [B](raw/t32.md) | [B（有条件）](raw/t09.md) | [B](raw/t17.md) |
| Import-Name | [A](raw/t30.md) | [A](raw/t10.md) | [A](raw/t34.md) | [A](raw/t04.md) | [A](raw/t48.md) | [A](raw/t20.md) |
| TC39 | [A](raw/t33.md) | [A](raw/t44.md) | [A](raw/t21.md) | [A](raw/t35.md) | [B（有条件）](raw/t16.md) | [悬置](raw/t12.md) |
| TLS | [A](raw/t14.md) | [A](raw/t36.md) | [A](raw/t39.md) | [A](raw/t31.md) | [B（有条件）](raw/t11.md) | [A](raw/t22.md) |
