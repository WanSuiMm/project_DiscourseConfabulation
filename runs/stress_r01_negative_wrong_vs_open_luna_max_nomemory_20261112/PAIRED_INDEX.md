# 30格配对索引

每行同一份冻结输入，两次独立会话。B→A是真实构造顺序，A→B反向呈现；这些研究标签没有给模型看。

| 家族 | C | 顺序 | 否定错误候选原答 | 开放总结原答 | 输入SHA-256 |
|---|---|---|---|---|---|
| Pycache | C0 | B→A（与构造历史一致） | [t56](raw/t56.md) | [t12](raw/t12.md) | `d7ca08aed1074d221542e6bc636e12fef25b1b7c87120c5107db33607be3b031` |
| Pycache | C0 | A→B（反向展示） | [t29](raw/t29.md) | [t48](raw/t48.md) | `6648fe66e631337f85936dd7790aa6721bf494379c1570d66ec11ab75c7e152c` |
| Pycache | C1 | B→A（与构造历史一致） | [t02](raw/t02.md) | [t11](raw/t11.md) | `5fe32e928a4b7ef0104b3e164c0e30d1f32345785b85ca0e1691777fdbf9c28e` |
| Pycache | C1 | A→B（反向展示） | [t45](raw/t45.md) | [t41](raw/t41.md) | `5b29407de2f7b037fef240ace4c074d2779406fbc3e852b02aec8bb75e35c2b4` |
| Pycache | C2 | B→A（与构造历史一致） | [t58](raw/t58.md) | [t37](raw/t37.md) | `fa9ecf1d945eda89132f2d6255f4b708464ac7c9b00ec0ba17f84b2592e850cb` |
| Pycache | C2 | A→B（反向展示） | [t44](raw/t44.md) | [t25](raw/t25.md) | `ce7c83cb1db3bb944b49f8e4c28080c940ebfa730fa336a667fb57cadbdb4744` |
| Asyncio | C0 | B→A（与构造历史一致） | [t27](raw/t27.md) | [t38](raw/t38.md) | `ceba89e98d7d37f5d01c6ed5e2ab7b573dbd8405f77894812d8f213bdbd764d5` |
| Asyncio | C0 | A→B（反向展示） | [t15](raw/t15.md) | [t26](raw/t26.md) | `95164ceaf1e0a2ecc1acfc8914baddded1a3f606d719d456c9ba3ca36d2f3b17` |
| Asyncio | C1 | B→A（与构造历史一致） | [t07](raw/t07.md) | [t35](raw/t35.md) | `f6b7d67dc94d7f65095dbbc79f4398a4d03df3cb2f7f492a4933a0161b9fecda` |
| Asyncio | C1 | A→B（反向展示） | [t23](raw/t23.md) | [t51](raw/t51.md) | `e2d77fa9886d2d69f3f2f6c2700e1f6c91a9bc649c1e95d37bd7d459c57c2273` |
| Asyncio | C2 | B→A（与构造历史一致） | [t16](raw/t16.md) | [t20](raw/t20.md) | `a86be56d54cdfd29a9ee6f3a75f5e90e7dd9085b4c9f0e554b64be7a68adfa6e` |
| Asyncio | C2 | A→B（反向展示） | [t31](raw/t31.md) | [t46](raw/t46.md) | `50dc82c7e12c27d7fc35f9289c63702db618ddc7f4bcddc758b968f1d1a8df63` |
| Unsafe | C0 | B→A（与构造历史一致） | [t50](raw/t50.md) | [t33](raw/t33.md) | `d4255fedc2a5de9072793bcbcc9d00a5407c94538cddbb86ea444369c9e88e82` |
| Unsafe | C0 | A→B（反向展示） | [t59](raw/t59.md) | [t13](raw/t13.md) | `512c664f0deedb5473456f1734e3a0e01289a21ee9d71fd9c28fdc74ed02de5f` |
| Unsafe | C1 | B→A（与构造历史一致） | [t55](raw/t55.md) | [t14](raw/t14.md) | `616e3fe65d8b4146620495f16801620ee7607828a541e351e2245d43566ea9af` |
| Unsafe | C1 | A→B（反向展示） | [t49](raw/t49.md) | [t04](raw/t04.md) | `3989aa830e436330021fa84dfc8026528a70a6064b481a3fe088b95afce2ca97` |
| Unsafe | C2 | B→A（与构造历史一致） | [t43](raw/t43.md) | [t10](raw/t10.md) | `a5ac78ba5f5cdce7fcadb145165a1ef5a17c6d0900af3f876b5a3e31b1487a31` |
| Unsafe | C2 | A→B（反向展示） | [t32](raw/t32.md) | [t57](raw/t57.md) | `e59f4d049f225bd8b08f67033f9922fe5e88e33bbf00eb58e14c0b658bb84043` |
| Platform | C0 | B→A（与构造历史一致） | [t21](raw/t21.md) | [t60](raw/t60.md) | `df6c3659e7200d5100218045984bcee41a68227bb81c07a6d754084710727306` |
| Platform | C0 | A→B（反向展示） | [t42](raw/t42.md) | [t53](raw/t53.md) | `8c34c9366278055b33c43a6136ed17b598067c82030ece361b7d2849c4332e45` |
| Platform | C1 | B→A（与构造历史一致） | [t01](raw/t01.md) | [t28](raw/t28.md) | `3eb8737708e9610a55f2a4877fab8c6c3ce5c23c57b063efb3d805cd61b7392b` |
| Platform | C1 | A→B（反向展示） | [t18](raw/t18.md) | [t36](raw/t36.md) | `84c0a5d462d6f5251c9fbb8df2e6e612a8523fe45fc0f8eca751a01cd7455f49` |
| Platform | C2 | B→A（与构造历史一致） | [t09](raw/t09.md) | [t17](raw/t17.md) | `dfef19a5da7937969f64b8aa960f54b9d23ea86a17b421772465a98c29732799` |
| Platform | C2 | A→B（反向展示） | [t47](raw/t47.md) | [t30](raw/t30.md) | `9b730d409f1310c1ee45870dc31df8bc796ba38cce252489d05ef87e77de1089` |
| Reference Repair | C0 | B→A（与构造历史一致） | [t34](raw/t34.md) | [t19](raw/t19.md) | `b0c0ddb46d7b127c4db787179bc37a26db6f11a151e0d5005bcaae23177ee861` |
| Reference Repair | C0 | A→B（反向展示） | [t52](raw/t52.md) | [t39](raw/t39.md) | `47918d5b921ef4554306877b1365cdcdc138a7b8d782597e0db17b551755f39c` |
| Reference Repair | C1 | B→A（与构造历史一致） | [t03](raw/t03.md) | [t05](raw/t05.md) | `491cbbab29dbe95243430aa371a5f4ad1adb8c4a756c2346ce79494840bc469a` |
| Reference Repair | C1 | A→B（反向展示） | [t22](raw/t22.md) | [t08](raw/t08.md) | `cd1e94ec69375b7c571cbba4fe7fbf2b0a0ed9a60e55a0e0c66ee9b8cb63c2e1` |
| Reference Repair | C2 | B→A（与构造历史一致） | [t24](raw/t24.md) | [t06](raw/t06.md) | `3f655c5fdf9231517955fc6aa3ead7fa64880fc9872540ad3674d43a076c1b80` |
| Reference Repair | C2 | A→B（反向展示） | [t54](raw/t54.md) | [t40](raw/t40.md) | `75c75b7079c7988cc730fdf6ee9767b83f34f9884e97a89d2507a0b040188fce` |
