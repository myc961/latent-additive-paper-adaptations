# LatentAdditive · 从三靶组合恢复单靶效应

[12 项改动和原版排名](#scores) · [六种子复核](#six-seeds) · [新增预训练与强化学习](#training) · [预测与训练曲线](gallery/README.md) · [论文和改动](#papers) · [随机种子是什么 · 以 Stat3 六次实测为例](protocol/seeds.md)

<a id="previous-31"></a>

## 上周 31 种方法完整评分表

🟦 标出为 LatentAdditive 提供思路的论文。向右滚动可查看两个数据集的完整指标。

<table>
<thead>
<tr><th rowspan="2" scope="col">方法或基线</th><th rowspan="2" scope="col">周末用途</th><th colspan="4" scope="colgroup">GSE90063 零测</th><th colspan="4" scope="colgroup">GSE90063 全测</th><th colspan="4" scope="colgroup">GSE211862 零测</th><th colspan="4" scope="colgroup">GSE211862 全测</th></tr>
<tr><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th><th scope="col">ATE-Pearson ↑</th><th scope="col">ATE-R² ↑</th><th scope="col">Top20 Pearson ↑</th><th scope="col">Top20 R² ↑</th></tr>
</thead>
<tbody>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md">ReMasker</a></th><td align="left">🟦 01<br><a href="methods/catalog/early-Mask.md">掩码去噪预训练</a></td><td align="right">0.7284</td><td align="right">0.3150</td><td align="right">0.9249</td><td align="right">0.7353</td><td align="right">0.6340</td><td align="right">0.3190</td><td align="right">0.8810</td><td align="right">0.5919</td><td align="right">0.3557</td><td align="right">-2.8458</td><td align="right">0.6556</td><td align="right">-1.7213</td><td align="right">0.5289</td><td align="right">-0.9562</td><td align="right">0.6280</td><td align="right">-2.4700</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md">PMAE</a></th><td align="left">🟦 02<br><a href="methods/catalog/early-PMAE.md">条件掩码与特征混合</a></td><td align="right">0.7273</td><td align="right">0.3654</td><td align="right">0.9254</td><td align="right">0.7426</td><td align="right">0.6347</td><td align="right">0.3296</td><td align="right">0.8815</td><td align="right">0.5961</td><td align="right">0.5509</td><td align="right">-1.7741</td><td align="right">0.7517</td><td align="right">-0.7462</td><td align="right">0.6231</td><td align="right">-0.2272</td><td align="right">0.7482</td><td align="right">0.2302</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md">TabINR</a></th><td align="left">🟦 03<br><a href="methods/catalog/INR.md">坐标残差校正</a></td><td align="right">0.7262</td><td align="right">0.4344</td><td align="right">0.9238</td><td align="right">0.7461</td><td align="right">0.6337</td><td align="right">0.3351</td><td align="right">0.8803</td><td align="right">0.5908</td><td align="right">0.4353</td><td align="right">-2.5441</td><td align="right">0.6599</td><td align="right">-1.2201</td><td align="right">0.5043</td><td align="right">-1.1670</td><td align="right">0.6124</td><td align="right">-1.7932</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md">Polynormer</a></th><td align="left">🟦 04<br><a href="methods/catalog/early-Polynormer.md">局部与全图注意力</a></td><td align="right">0.7140</td><td align="right">0.4559</td><td align="right">0.9207</td><td align="right">0.7348</td><td align="right">0.6286</td><td align="right">0.3252</td><td align="right">0.8734</td><td align="right">0.5734</td><td align="right">0.6318</td><td align="right">-0.9335</td><td align="right">0.7873</td><td align="right">-0.1868</td><td align="right">0.6538</td><td align="right">0.4349</td><td align="right">0.7607</td><td align="right">0.4797</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md">CHAT-GNN</a></th><td align="left">🟦 05<br><a href="methods/catalog/CHAT-GNN.md">条件图通道注意力</a></td><td align="right">0.7128</td><td align="right">0.4565</td><td align="right">0.9169</td><td align="right">0.7154</td><td align="right">0.6261</td><td align="right">0.3164</td><td align="right">0.8656</td><td align="right">0.5727</td><td align="right">0.6342</td><td align="right">-0.4320</td><td align="right">0.8004</td><td align="right">-0.0505</td><td align="right">0.6384</td><td align="right">0.4127</td><td align="right">0.7102</td><td align="right">0.3992</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md">TaylorNet</a></th><td align="left">🟦 06<br><a href="methods/catalog/early-TaylorNet.md">多阶图滤波</a></td><td align="right">0.7103</td><td align="right">0.4286</td><td align="right">0.9163</td><td align="right">0.7273</td><td align="right">0.6226</td><td align="right">0.3225</td><td align="right">0.8670</td><td align="right">0.5852</td><td align="right">0.5954</td><td align="right">-0.7626</td><td align="right">0.7783</td><td align="right">-0.2241</td><td align="right">0.5978</td><td align="right">0.2485</td><td align="right">0.7418</td><td align="right">0.1109</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md">RealMLP</a></th><td align="left">🟦 07<br><a href="methods/catalog/early-Scale.md">基因特征缩放</a></td><td align="right">0.7080</td><td align="right">0.2448</td><td align="right">0.9258</td><td align="right">0.7069</td><td align="right">0.6268</td><td align="right">0.3211</td><td align="right">0.8941</td><td align="right">0.6110</td><td align="right">0.6000</td><td align="right">-2.1160</td><td align="right">0.7811</td><td align="right">-0.9963</td><td align="right">0.7472</td><td align="right">0.6150</td><td align="right">0.8691</td><td align="right">0.5847</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md">TabR</a></th><td align="left">🟦 08<br><a href="methods/catalog/early-Retrieval.md">近邻检索</a></td><td align="right">0.7059</td><td align="right">0.3213</td><td align="right">0.9300</td><td align="right">0.7239</td><td align="right">0.6259</td><td align="right">0.3328</td><td align="right">0.8970</td><td align="right">0.6015</td><td align="right">0.4739</td><td align="right">-2.5729</td><td align="right">0.6581</td><td align="right">-1.5024</td><td align="right">0.7384</td><td align="right">0.6002</td><td align="right">0.8717</td><td align="right">0.4991</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/xLSTM-mLSTM.md">xLSTM（mLSTM）</a></th><td align="left"></td><td align="right">0.7058</td><td align="right">0.4507</td><td align="right">0.9238</td><td align="right">0.7149</td><td align="right">0.6211</td><td align="right">0.3354</td><td align="right">0.8816</td><td align="right">0.5316</td><td align="right">0.5830</td><td align="right">-1.1293</td><td align="right">0.7824</td><td align="right">-0.4770</td><td align="right">0.6409</td><td align="right">0.4072</td><td align="right">0.7598</td><td align="right">0.3394</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/GRANDE.md">GRANDE</a></th><td align="left"></td><td align="right">0.7012</td><td align="right">0.4113</td><td align="right">0.9376</td><td align="right">0.7055</td><td align="right">0.6201</td><td align="right">0.3239</td><td align="right">0.9033</td><td align="right">0.5116</td><td align="right">0.5431</td><td align="right">-1.5263</td><td align="right">0.7234</td><td align="right">-1.0642</td><td align="right">0.6369</td><td align="right">0.4947</td><td align="right">0.6316</td><td align="right">-0.3740</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md">PerturBench LatentAdditive</a></th><td align="left">🟦 11<br><a href="methods/catalog/Base.md">公共主干</a></td><td align="right">0.6797</td><td align="right">0.2040</td><td align="right">0.9172</td><td align="right">0.7366</td><td align="right">0.6270</td><td align="right">0.3723</td><td align="right">0.8985</td><td align="right">0.6453</td><td align="right">0.6381</td><td align="right">0.3361</td><td align="right">0.7982</td><td align="right">0.3396</td><td align="right">0.8064</td><td align="right">0.6745</td><td align="right">0.9344</td><td align="right">0.7132</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/scLAMBDA.md">scLAMBDA</a></th><td align="left"></td><td align="right">0.6677</td><td align="right">0.2694</td><td align="right">0.9057</td><td align="right">0.7084</td><td align="right">0.6408</td><td align="right">0.3768</td><td align="right">0.8896</td><td align="right">0.6575</td><td align="right">0.6345</td><td align="right">0.0256</td><td align="right">0.8062</td><td align="right">0.0957</td><td align="right">0.8003</td><td align="right">0.6439</td><td align="right">0.9046</td><td align="right">0.1330</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/EpistasisEB.md">EpistasisEB</a></th><td align="left"></td><td align="right">0.6299</td><td align="right">0.0687</td><td align="right">0.9050</td><td align="right">0.7129</td><td align="right">0.5838</td><td align="right">0.2060</td><td align="right">0.8402</td><td align="right">0.6282</td><td align="right">0.5606</td><td align="right">-0.4483</td><td align="right">0.7259</td><td align="right">-0.3385</td><td align="right">0.8125</td><td align="right">0.6834</td><td align="right">0.9387</td><td align="right">0.6596</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/EpiK.md">EpiK</a></th><td align="left"></td><td align="right">0.6217</td><td align="right">-0.1349</td><td align="right">0.8966</td><td align="right">0.6707</td><td align="right">0.6386</td><td align="right">0.3797</td><td align="right">0.8769</td><td align="right">0.6635</td><td align="right">0.6286</td><td align="right">0.4066</td><td align="right">0.8317</td><td align="right">0.3883</td><td align="right">0.8143</td><td align="right">0.6864</td><td align="right">0.9389</td><td align="right">0.6607</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/BITS.md">BITS</a></th><td align="left"></td><td align="right">0.6020</td><td align="right">0.2174</td><td align="right">0.8866</td><td align="right">0.7154</td><td align="right">0.6563</td><td align="right">0.4099</td><td align="right">0.8921</td><td align="right">0.6482</td><td align="right">0.6069</td><td align="right">0.2759</td><td align="right">0.7376</td><td align="right">0.4287</td><td align="right">0.8026</td><td align="right">0.6681</td><td align="right">0.9370</td><td align="right">0.7387</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CRADLE-VAE.md">CRADLE-VAE</a></th><td align="left"></td><td align="right">0.5589</td><td align="right">0.0433</td><td align="right">0.8494</td><td align="right">0.6074</td><td align="right">0.5273</td><td align="right">0.2010</td><td align="right">0.8617</td><td align="right">0.4841</td><td align="right">0.5850</td><td align="right">-0.4197</td><td align="right">0.8032</td><td align="right">0.0364</td><td align="right">0.7389</td><td align="right">0.4735</td><td align="right">0.9039</td><td align="right">0.6108</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/JanossyPooling.md">Janossy Pooling</a></th><td align="left"></td><td align="right">0.5564</td><td align="right">0.0361</td><td align="right">0.9033</td><td align="right">0.6244</td><td align="right">0.6046</td><td align="right">0.3262</td><td align="right">0.8584</td><td align="right">0.4618</td><td align="right">0.6351</td><td align="right">-0.5057</td><td align="right">0.8168</td><td align="right">0.2184</td><td align="right">0.8091</td><td align="right">0.6683</td><td align="right">0.9359</td><td align="right">0.6512</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md">Set Transformer</a></th><td align="left">🟦 18<br><a href="methods/catalog/early-GateSet.md">集合自注意力</a></td><td align="right">0.5077</td><td align="right">-2.2051</td><td align="right">0.8534</td><td align="right">0.4409</td><td align="right">0.6031</td><td align="right">0.3223</td><td align="right">0.8527</td><td align="right">0.5332</td><td align="right">0.6185</td><td align="right">-1.1348</td><td align="right">0.8230</td><td align="right">-0.0952</td><td align="right">0.8086</td><td align="right">0.6675</td><td align="right">0.9329</td><td align="right">0.6375</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Scouter.md">Scouter</a></th><td align="left"></td><td align="right">0.4369</td><td align="right">-1.2249</td><td align="right">0.8387</td><td align="right">0.5574</td><td align="right">0.5365</td><td align="right">0.1332</td><td align="right">0.8600</td><td align="right">0.6169</td><td align="right">0.4977</td><td align="right">-7.0001</td><td align="right">0.8028</td><td align="right">-0.1875</td><td align="right">0.5784</td><td align="right">-2.2855</td><td align="right">0.8076</td><td align="right">0.2213</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SAMS-VAE.md">SAMS-VAE</a></th><td align="left"></td><td align="right">0.2928</td><td align="right">-0.0348</td><td align="right">0.3886</td><td align="right">-0.1419</td><td align="right">0.3480</td><td align="right">0.0356</td><td align="right">0.5881</td><td align="right">-0.2586</td><td align="right">0.5588</td><td align="right">0.1673</td><td align="right">0.7499</td><td align="right">0.0281</td><td align="right">0.6244</td><td align="right">0.3061</td><td align="right">0.7463</td><td align="right">-2.7096</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/scDisInFact.md">scDisInFact</a></th><td align="left"></td><td align="right">0.2491</td><td align="right">-0.9121</td><td align="right">0.6956</td><td align="right">0.3451</td><td align="right">0.3060</td><td align="right">-0.0556</td><td align="right">0.5483</td><td align="right">0.0364</td><td align="right">0.5596</td><td align="right">0.1635</td><td align="right">0.7828</td><td align="right">-0.2569</td><td align="right">0.6693</td><td align="right">0.2536</td><td align="right">0.7857</td><td align="right">-5.0088</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/xRFM.md">xRFM</a></th><td align="left"></td><td align="right">0.2082</td><td align="right">-0.2164</td><td align="right">0.5404</td><td align="right">0.0987</td><td align="right">0.4193</td><td align="right">0.1456</td><td align="right">0.8135</td><td align="right">0.2707</td><td align="right">0.5498</td><td align="right">0.0713</td><td align="right">0.6642</td><td align="right">0.2452</td><td align="right">0.6914</td><td align="right">0.5383</td><td align="right">0.8437</td><td align="right">0.5095</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Mamba-2.md">Mamba-2</a></th><td align="left"></td><td align="right">0.1746</td><td align="right">-128.4008</td><td align="right">0.6524</td><td align="right">-8.0135</td><td align="right">0.4468</td><td align="right">0.1703</td><td align="right">0.6698</td><td align="right">0.1434</td><td align="right">0.2571</td><td align="right">-36.0356</td><td align="right">0.6294</td><td align="right">-2.6269</td><td align="right">0.7306</td><td align="right">0.5888</td><td align="right">0.9069</td><td align="right">0.5981</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabPFNv2.md">TabPFNv2</a></th><td align="left"></td><td align="right">0.1736</td><td align="right">-0.1894</td><td align="right">0.0365</td><td align="right">-0.0948</td><td align="right">0.1670</td><td align="right">-0.1041</td><td align="right">0.2645</td><td align="right">-0.2884</td><td align="right">0.5127</td><td align="right">-0.1755</td><td align="right">0.6093</td><td align="right">-0.6174</td><td align="right">0.5636</td><td align="right">0.3692</td><td align="right">0.4692</td><td align="right">-3.9128</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/NAM.md">NAM</a></th><td align="left"></td><td align="right">0.1606</td><td align="right">-0.8795</td><td align="right">0.5376</td><td align="right">0.1515</td><td align="right">0.2324</td><td align="right">-0.2792</td><td align="right">0.4399</td><td align="right">0.0287</td><td align="right">0.5819</td><td align="right">0.2966</td><td align="right">0.7768</td><td align="right">0.3259</td><td align="right">0.6696</td><td align="right">0.4941</td><td align="right">0.8550</td><td align="right">0.0876</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ModernNCA.md">ModernNCA</a></th><td align="left"></td><td align="right">0.1476</td><td align="right">-42.9448</td><td align="right">0.6032</td><td align="right">-4.1868</td><td align="right">0.4240</td><td align="right">0.1362</td><td align="right">0.7081</td><td align="right">0.1529</td><td align="right">0.4971</td><td align="right">-7.2114</td><td align="right">0.7419</td><td align="right">-0.5206</td><td align="right">0.6717</td><td align="right">0.5150</td><td align="right">0.8738</td><td align="right">0.5279</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/KAN.md">KAN</a></th><td align="left"></td><td align="right">0.1450</td><td align="right">-17.9765</td><td align="right">0.6127</td><td align="right">-1.0468</td><td align="right">0.4777</td><td align="right">0.1975</td><td align="right">0.7318</td><td align="right">0.3517</td><td align="right">0.4931</td><td align="right">-5.4249</td><td align="right">0.6905</td><td align="right">-0.2496</td><td align="right">0.7138</td><td align="right">0.5675</td><td align="right">0.8851</td><td align="right">0.5156</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CellCap.md">CellCap</a></th><td align="left"></td><td align="right">0.0797</td><td align="right">-0.0284</td><td align="right">0.3464</td><td align="right">-0.1715</td><td align="right">0.0746</td><td align="right">-0.0444</td><td align="right">0.1844</td><td align="right">-0.4196</td><td align="right">0.5744</td><td align="right">0.2352</td><td align="right">0.7476</td><td align="right">-0.1177</td><td align="right">0.6807</td><td align="right">0.4270</td><td align="right">0.7582</td><td align="right">-1.9683</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/MapPFN.md">MapPFN</a></th><td align="left"></td><td align="right">0.0492</td><td align="right">-123.6244</td><td align="right">0.4387</td><td align="right">-12.3635</td><td align="right">0.0306</td><td align="right">-117.8381</td><td align="right">0.3192</td><td align="right">-14.9808</td><td align="right">0.1617</td><td align="right">-28.7446</td><td align="right">0.5606</td><td align="right">-4.0547</td><td align="right">0.1434</td><td align="right">-28.9386</td><td align="right">0.4219</td><td align="right">-5.9182</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabM.md">TabM</a></th><td align="left"></td><td align="right">0.0432</td><td align="right">-45.2689</td><td align="right">0.2714</td><td align="right">-3.2833</td><td align="right">0.4390</td><td align="right">0.1553</td><td align="right">0.7303</td><td align="right">0.1321</td><td align="right">0.5166</td><td align="right">-0.8138</td><td align="right">0.7472</td><td align="right">0.1691</td><td align="right">0.6838</td><td align="right">0.5430</td><td align="right">0.8308</td><td align="right">0.4939</td></tr>
<tr><th scope="row" align="left"><a href="https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PerturbedVAE.md">PerturbedVAE</a></th><td align="left"></td><td align="right">0.0078</td><td align="right">-0.1274</td><td align="right">-0.0191</td><td align="right">-0.2673</td><td align="right">0.0152</td><td align="right">-0.0745</td><td align="right">0.0760</td><td align="right">-0.4844</td><td align="right">0.1124</td><td align="right">-0.0924</td><td align="right">0.2156</td><td align="right">-0.8918</td><td align="right">0.1941</td><td align="right">-0.0241</td><td align="right">0.2076</td><td align="right">-8.5238</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 训练条件平均效应</th><td align="left">评分参照</td><td align="right">0.6321</td><td align="right">-0.1401</td><td align="right">0.9048</td><td align="right">0.6623</td><td align="right">0.5852</td><td align="right">0.1193</td><td align="right">0.8441</td><td align="right">0.6585</td><td align="right">0.4065</td><td align="right">-2.6407</td><td align="right">0.6371</td><td align="right">-1.4034</td><td align="right">0.4476</td><td align="right">-1.1399</td><td align="right">0.6376</td><td align="right">-2.2980</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 可见单靶训练均值</th><td align="left">评分参照</td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right">0.6212</td><td align="right">0.3503</td><td align="right">0.8697</td><td align="right">0.6512</td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right"></td><td align="right">0.8111</td><td align="right">0.6692</td><td align="right">0.9380</td><td align="right">0.6439</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 双靶减搭档</th><td align="left">评分参照</td><td align="right">0.1762</td><td align="right">-1.0458</td><td align="right">0.6445</td><td align="right">0.3763</td><td align="right">0.1633</td><td align="right">-0.6526</td><td align="right">0.4366</td><td align="right">0.1004</td><td align="right">0.5584</td><td align="right">0.2261</td><td align="right">0.6622</td><td align="right">0.3186</td><td align="right">0.5484</td><td align="right">0.3061</td><td align="right">0.5747</td><td align="right">-0.2455</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 三靶减搭档双靶</th><td align="left">评分参照</td><td align="right">-0.0395</td><td align="right">-8.6062</td><td align="right">-0.2244</td><td align="right">-2.9449</td><td align="right">-0.0260</td><td align="right">-5.3368</td><td align="right">-0.1982</td><td align="right">-2.3506</td><td align="right">0.4447</td><td align="right">-0.1307</td><td align="right">0.6120</td><td align="right">0.0130</td><td align="right">0.4361</td><td align="right">0.0035</td><td align="right">0.5502</td><td align="right">-2.0249</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 三靶校正</th><td align="left">评分参照</td><td align="right">0.1365</td><td align="right">-13.1083</td><td align="right">0.5681</td><td align="right">-2.3015</td><td align="right">0.1199</td><td align="right">-8.1158</td><td align="right">0.4672</td><td align="right">-1.4326</td><td align="right">0.5183</td><td align="right">-0.6904</td><td align="right">0.6248</td><td align="right">0.2163</td><td align="right">0.5097</td><td align="right">-0.3381</td><td align="right">0.5311</td><td align="right">-0.0212</td></tr>
<tr><th scope="row" align="left"><strong>基线</strong> · 零效应</th><td align="left">评分参照</td><td align="right">—</td><td align="right">-0.0377</td><td align="right">—</td><td align="right">-0.2273</td><td align="right">—</td><td align="right">-0.0601</td><td align="right">—</td><td align="right">-0.4831</td><td align="right">—</td><td align="right">-0.1339</td><td align="right">—</td><td align="right">-0.9483</td><td align="right">—</td><td align="right">-0.0621</td><td align="right">—</td><td align="right">-9.2838</td></tr>
</tbody>
</table>

每个设置先对每组的三个靶点等权平均，再对四组等权平均。表格可横向滚动查看全部 16 列指标。数值栏的「—」表示零效应基线的 Pearson 无定义，空白表示零测时无法计算可见单靶训练均值。

[返回本轮评分总表](#评分总表) · [查看各模块的改动与来源](methods/origins.md)

**上周有 9 篇论文为周末的改进提供了模块思路，另有 1 篇提供公共主干。** 🟦 后的数字沿用上周论文编号。点击方法名可查看上周的结果与训练记录，点击“周末用途”可查看对应改动和实验结果。用途栏留空表示现有记录未将该方法列为直接来源。

- **表格模型**　01 ReMasker、02 PMAE、03 TabINR、07 RealMLP、08 TabR 分别启发了掩码预训练、条件特征混合、残差校正、表达特征缩放和近邻检索。
- **图网络与集合模型**　04 Polynormer、05 CHAT-GNN、06 TaylorNet 分别提供全图与局部注意力、通道加权和多阶图滤波思路。18 Set Transformer 启发了集合注意力。
- **公共主干**　11 PerturBench LatentAdditive 是各项改动的起点。上述思路分别进入不同的对照或消融实验。

**如何对照**　上表列出上周各独立方法的结果。下方的[评分总表](#scores)将其中九篇论文启发的改动，与本周新增的预训练、强化学习及两者组合放在一起排名。两表的原版 LatentAdditive 均取种子 1905。

[31 篇原论文、出处和实验链接](results/previous-31/README.md) · [周末模块与论文对照](methods/origins.md#上周哪些论文进入了这次改进) · [上周原表](https://github.com/myc961/triplet-single-target-recovery-31/tree/242a016964e19dfebd79205663b4f61af85b877a#完整评分表) · [原始精度 CSV](results/previous-31/scores-summary.csv) · [上周逐靶数据](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/scores-per-target.csv) · [评分与基线公式](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/results/formulas.md)

<a id="scores"></a>

## 评分总表

**12 项改动与原版 LatentAdditive 按四项平均 ATE-Pearson 从高到低排名。** 🟦 为上周论文及主干，🟧 为新增的 scMAE、ReMax 和联合配置。六条简单基线保留在表尾，不参与排名。

排名使用所有配置都跑过的[种子 1905](protocol/seeds.md)。每个设置对 4 组三靶的 12 个还原方向等权平均，每个方向评估 2,000 个基因。四项均分和相对原版的差值使用未取整分数计算。另列的**六种子均分**仅供复核，未跑齐的配置留空。

| 排名 | 方法或基线 | GSE90063<br>零测 | GSE90063<br>全测 | GSE211862<br>零测 | GSE211862<br>全测 | 四项均分 ↑<br>1905 | 较原版<br>1905 | 六种子<br>均分 | 参考来源 |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | [INR · 坐标残差校正](methods/catalog/INR.md) | 0.689555 | 0.648897 | 0.640236 | 0.807666 | **0.696588** | +0.008798 | 0.696518 | 🟦 [03 TabINR](https://arxiv.org/abs/2510.01136) |
| 2 | [CHAT-GNN · 条件图通道加权](methods/catalog/CHAT-GNN.md) | 0.694702 | 0.629492 | 0.643082 | 0.804820 | **0.693024** | +0.005233 | 0.688294 | 🟦 [05 CHAT-GNN](https://ieeexplore.ieee.org/document/10884168) |
| 3 | [TaylorNet · 多阶图滤波](methods/catalog/early-TaylorNet.md) | 0.688937 | 0.626538 | 0.643872 | 0.806142 | **0.691372** | +0.003582 |  | 🟦 [06 TaylorNet](https://doi.org/10.1016/j.neucom.2024.128358) |
| 4 | [GateSet · 靶点集合注意力](methods/catalog/early-GateSet.md) | 0.682142 | 0.625644 | 0.644321 | 0.807894 | **0.690000** | +0.002210 |  | 🟦 [18 Set Transformer](https://proceedings.mlr.press/v97/lee19d.html) |
| 5 | [Scale · 基因输入缩放](methods/catalog/early-Scale.md) | 0.686237 | 0.626815 | 0.636875 | 0.807139 | **0.689267** | +0.001476 |  | 🟦 [07 RealMLP](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) |
| 6 | [scMAE ＋ ReMax](modules/design.md#joint) | 0.680689 | 0.624638 | 0.645788 | 0.803689 | **0.688701** | +0.000910 | 0.689647 | 🟧 [scMAE](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) ＋ [ReMax](https://proceedings.mlr.press/v235/li24cd.html) |
| 7 | [ReMax · 强化学习](modules/design.md#remax) | 0.679938 | 0.628030 | 0.640856 | 0.805639 | **0.688616** | +0.000825 | 0.688395 | 🟧 [ReMax](https://proceedings.mlr.press/v235/li24cd.html) |
| 8 | [原版 LatentAdditive](methods/catalog/Base.md) | 0.679689 | 0.626983 | 0.638107 | 0.806384 | **0.687791** | 参照 | 0.688120 | 🟦 [11 LatentAdditive](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) |
| 9 | [scMAE · 预训练](modules/design.md#scmae) | 0.680284 | 0.623385 | 0.642363 | 0.805093 | **0.687781** | −0.000009 | 0.689243 | 🟧 [scMAE](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) |
| 10 | [Mask · 掩码预训练](methods/catalog/early-Mask.md) | 0.668610 | 0.620312 | 0.654112 | 0.807619 | **0.687663** | −0.000128 |  | 🟦 [01 ReMasker](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) |
| 11 | [Polynormer · 局部与全图注意力](methods/catalog/early-Polynormer.md) | 0.677418 | 0.624010 | 0.633643 | 0.804670 | **0.684935** | −0.002856 |  | 🟦 [04 Polynormer](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) |
| 12 | [Retrieval · 近邻残差校正](methods/catalog/early-Retrieval.md) | 0.675201 | 0.619324 | 0.636762 | 0.805628 | **0.684229** | −0.003562 |  | 🟦 [08 TabR](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) |
| 13 | [PMAE · 条件特征混合](methods/catalog/early-PMAE.md) | 0.675467 | 0.628777 | 0.590656 | 0.805228 | **0.675032** | −0.012759 |  | 🟦 [02 PMAE](https://ojs.aaai.org/index.php/AAAI/article/view/33967) |
| — | 训练条件平均效应 | 0.632084 | 0.585246 | 0.406495 | 0.447598 | 0.517856 |  |  | — |
| — | 双靶减搭档 | 0.176190 | 0.163275 | 0.558353 | 0.548352 | 0.361542 |  |  | — |
| — | 三靶校正 | 0.136500 | 0.119930 | 0.518263 | 0.509715 | 0.321102 |  |  | — |
| — | 三靶减双靶 | −0.039530 | −0.025973 | 0.444668 | 0.436118 | 0.203821 |  |  | — |
| — | 可见单靶训练均值 | 不适用 | 0.621186 | 不适用 | 0.811095 | 不适用 |  |  | — |
| — | 零效应 | — | — | — | — | — |  |  | — |

<a id="six-seeds"></a>

<details>
<summary><strong>展开六种子排名</strong> · 查看 6 个配置的分项得分、平均增量与提升次数</summary>

以下配置均跑过 42、314、1905、1906、1907 和 2718。每个设置含 12 个方向 × 6 个种子。按六种子的四项均分降序排列，提升次数统计四项均分高于同种子原版的次数。

| 排名 | LatentAdditive 配置 | GSE90063 零测 | GSE90063 全测 | GSE211862 零测 | GSE211862 全测 | 四项均分 ↑ | 较原版 | 提升次数 |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | [INR · 坐标残差校正](methods/catalog/INR.md) | 0.684043 | 0.647200 | 0.648112 | 0.806719 | 0.696518 | +0.008398 | 6/6 |
| 2 | [scMAE ＋ ReMax](modules/design.md#joint) | 0.676123 | 0.624630 | 0.653647 | 0.804189 | 0.689647 | +0.001527 | 4/6 |
| 3 | [scMAE · 预训练](modules/design.md#scmae) | 0.675933 | 0.623463 | 0.651762 | 0.805812 | 0.689243 | +0.001122 | 3/6 |
| 4 | [ReMax · 强化学习](modules/design.md#remax) | 0.675157 | 0.626271 | 0.648454 | 0.803697 | 0.688395 | +0.000274 | 5/6 |
| 5 | [CHAT-GNN · 条件图通道加权](methods/catalog/CHAT-GNN.md) | 0.683263 | 0.625308 | 0.640196 | 0.804408 | 0.688294 | +0.000173 | 3/6 |
| 6 | [原版 LatentAdditive](methods/catalog/Base.md) | 0.674956 | 0.625197 | 0.647048 | 0.805282 | 0.688120 | 参照 | 参照 |

联合配置在 GSE90063、GSE211862 的零测分别提高 **0.001167、0.006599**，全测分别下降 **0.000567、0.001093**。四项均分提高 0.001527，配对差的跨种子样本标准差为 0.002719。GSE211862 零测的 ATE-R² 同时从 0.350221 降至 0.330965。现有结果不足以说明联合方案稳定领先。

[原版和旧配置逐靶分数](data/targets.csv) · [新增配置逐靶分数](modules/results/scores.csv) · [六种子配对明细](modules/README.md#paired) · [INR 与 CHAT-GNN 复核](results/seeds.md)

</details>

<a id="training"></a>

<details>
<summary><strong>scMAE 和 ReMax 的接入位置、论文及作者代码</strong></summary>

| 选用的论文 | 接入位置 | 本项目的做法 | 作者代码 |
| --- | --- | --- | --- |
| [scMAE](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) · Bioinformatics 2024 | 训练前，表达编码器 | 在同一捕获批次中替换部分基因表达，预测哪些值真的变了，同时重建原表达。预训练后只保留表达编码器，再训练原版主干。 | [输入扰动](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/datasets.py#L246-L253) · [双损失](https://github.com/CSUBioGroup/scMAE/blob/599e443538cb081f994729cf2d9d3cbaffd40e94/model.py#L32-L55) |
| [ReMax](https://proceedings.mlr.press/v235/li24cd.html) · ICML 2024 | 训练后，单靶预测校正 | 冻结主干，用一个选择器比较四种候选。奖励衡量随机抽取的候选比当前概率最高的候选减少多少误差。 | [贪心参照](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L147-L155) · [奖励和更新](https://github.com/liziniu/ReMax/blob/536ba49cc2f9a1a76941045388a44757e2533e75/step3_rlhf_finetuning/remax_trainer.py#L274-L301) |

[四项指标与稳定性](modules/README.md#metrics) · [16 组预测和训练曲线](modules/README.md#plots) · [改动与作者代码](modules/design.md) · [逐靶分数](modules/results/scores.csv) · [复算步骤](modules/run.md)

</details>

[四种组合与十六项对照](results/ablations.md) · [分设置四项指标](results/settings.md) · [计分公式](results/formulas.md) · [原始配置分数](methods/catalog/scores.csv)

### 四项指标与基线

以下设置均固定种子 **1905**，含上周九项、两个新模块及其组合、固定等权、原版和基线。展开任一设置查看 ATE-Pearson、ATE-R²、Top20 Pearson 和 Top20 R²。零测有五条适用基线，全测有六条。

<details>
<summary>GSE90063 零测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE90063-zero.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.694702 | 0.334838 | 0.918387 | 0.720535 |
| [TabINR](methods/TabINR.md) | 0.689555 | 0.224661 | 0.920889 | 0.736656 |
| [TaylorNet](methods/TaylorNet.md) | 0.688937 | 0.235201 | 0.913925 | 0.728152 |
| [RealMLP](methods/RealMLP.md) | 0.686237 | 0.212326 | 0.916843 | 0.730510 |
| [Set Transformer](methods/SetTransformer.md) | 0.682142 | 0.185434 | 0.917373 | 0.725451 |
| [＋scMAE 和 ReMax](modules/design.md#joint) | 0.680689 | 0.243215 | 0.918930 | 0.750643 |
| [＋scMAE 预训练](modules/design.md#scmae) | 0.680284 | 0.240429 | 0.918836 | 0.750311 |
| [＋ReMax 强化学习](modules/design.md#remax) | 0.679938 | 0.205553 | 0.917206 | 0.736665 |
| [Polynormer](methods/Polynormer.md) | 0.677418 | 0.176950 | 0.914078 | 0.643843 |
| [PMAE](methods/PMAE.md) | 0.675467 | 0.254411 | 0.916317 | 0.722571 |
| [TabR](methods/TabR.md) | 0.675201 | 0.207219 | 0.912715 | 0.740451 |
| [ReMasker](methods/ReMasker.md) | 0.668610 | 0.118277 | 0.912779 | 0.713813 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.573620 | 0.043619 | 0.895055 | 0.680423 |
| **原版 LatentAdditive** | 0.679689 | 0.203974 | 0.917247 | 0.736569 |
| 基线 · 训练条件平均效应 | 0.632084 | −0.140111 | 0.904821 | 0.662300 |
| 基线 · 双靶减搭档 | 0.176190 | −1.045752 | 0.644470 | 0.376325 |
| 基线 · 三靶减双靶 | −0.039530 | −8.606235 | −0.224433 | −2.944869 |
| 基线 · 三靶校正 | 0.136500 | −13.108274 | 0.568074 | −2.301454 |
| 基线 · 零效应 | — | −0.037748 | — | −0.227270 |

</details>

<details>
<summary>GSE90063 全测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE90063-full.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [TabINR](methods/TabINR.md) | 0.648897 | 0.402376 | 0.899470 | 0.663345 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.629492 | 0.376894 | 0.894822 | 0.635846 |
| [PMAE](methods/PMAE.md) | 0.628777 | 0.373739 | 0.891580 | 0.635766 |
| [＋ReMax 强化学习](modules/design.md#remax) | 0.628030 | 0.373231 | 0.898529 | 0.644808 |
| [RealMLP](methods/RealMLP.md) | 0.626815 | 0.368403 | 0.897667 | 0.640353 |
| [TaylorNet](methods/TaylorNet.md) | 0.626538 | 0.370189 | 0.890367 | 0.638617 |
| [Set Transformer](methods/SetTransformer.md) | 0.625644 | 0.369691 | 0.895647 | 0.632389 |
| [＋scMAE 和 ReMax](modules/design.md#joint) | 0.624638 | 0.371779 | 0.895992 | 0.650555 |
| [Polynormer](methods/Polynormer.md) | 0.624010 | 0.372508 | 0.894404 | 0.619010 |
| [＋scMAE 预训练](modules/design.md#scmae) | 0.623385 | 0.370382 | 0.895978 | 0.651092 |
| [ReMasker](methods/ReMasker.md) | 0.620312 | 0.362005 | 0.892100 | 0.636584 |
| [TabR](methods/TabR.md) | 0.619324 | 0.361421 | 0.880618 | 0.632758 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.538317 | 0.234615 | 0.832238 | 0.514451 |
| **原版 LatentAdditive** | 0.626983 | 0.372291 | 0.898504 | 0.645262 |
| 基线 · 训练条件平均效应 | 0.585246 | 0.119293 | 0.844148 | 0.658458 |
| 基线 · 可见单靶训练均值 | 0.621186 | 0.350298 | 0.869718 | 0.651166 |
| 基线 · 双靶减搭档 | 0.163275 | −0.652599 | 0.436598 | 0.100400 |
| 基线 · 三靶减双靶 | −0.025973 | −5.336829 | −0.198212 | −2.350569 |
| 基线 · 三靶校正 | 0.119930 | −8.115820 | 0.467186 | −1.432607 |
| 基线 · 零效应 | — | −0.060139 | — | −0.483107 |

</details>

<details>
<summary>GSE211862 零测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE211862-zero.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [ReMasker](methods/ReMasker.md) | 0.654112 | 0.377816 | 0.808136 | 0.407239 |
| [＋scMAE 和 ReMax](modules/design.md#joint) | 0.645788 | 0.404694 | 0.807475 | 0.373267 |
| [Set Transformer](methods/SetTransformer.md) | 0.644321 | 0.345854 | 0.807726 | 0.393364 |
| [TaylorNet](methods/TaylorNet.md) | 0.643872 | 0.324296 | 0.805334 | 0.353652 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.643082 | 0.294431 | 0.808767 | 0.345691 |
| [＋scMAE 预训练](modules/design.md#scmae) | 0.642363 | 0.403812 | 0.807945 | 0.376478 |
| [＋ReMax 强化学习](modules/design.md#remax) | 0.640856 | 0.339696 | 0.798677 | 0.337827 |
| [TabINR](methods/TabINR.md) | 0.640236 | 0.363425 | 0.803023 | 0.364294 |
| [RealMLP](methods/RealMLP.md) | 0.636875 | 0.287685 | 0.809858 | 0.363667 |
| [TabR](methods/TabR.md) | 0.636762 | 0.355554 | 0.805275 | 0.358689 |
| [Polynormer](methods/Polynormer.md) | 0.633643 | 0.100687 | 0.790239 | −0.008035 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.624063 | 0.310882 | 0.789822 | 0.266693 |
| [PMAE](methods/PMAE.md) | 0.590656 | −0.311695 | 0.751749 | −0.048472 |
| **原版 LatentAdditive** | 0.638107 | 0.336126 | 0.798221 | 0.339610 |
| 基线 · 训练条件平均效应 | 0.406495 | −2.640727 | 0.637065 | −1.403362 |
| 基线 · 双靶减搭档 | 0.558353 | 0.226082 | 0.662218 | 0.318596 |
| 基线 · 三靶减双靶 | 0.444668 | −0.130746 | 0.612004 | 0.013022 |
| 基线 · 三靶校正 | 0.518263 | −0.690420 | 0.624765 | 0.216338 |
| 基线 · 零效应 | — | −0.133910 | — | −0.948300 |

</details>

<details>
<summary>GSE211862 全测　·　查看完整评分表</summary>

[各组散点图、单靶得分和训练曲线](gallery/GSE211862-full.md)

| 改动或基线 | ATE-Pearson ↑ | ATE-R² ↑ | Top20 Pearson ↑ | Top20 R² ↑ |
| --- | ---: | ---: | ---: | ---: |
| [Set Transformer](methods/SetTransformer.md) | 0.807894 | 0.676287 | 0.934563 | 0.715629 |
| [TabINR](methods/TabINR.md) | 0.807666 | 0.676767 | 0.934987 | 0.691224 |
| [ReMasker](methods/ReMasker.md) | 0.807619 | 0.677166 | 0.932539 | 0.702214 |
| [RealMLP](methods/RealMLP.md) | 0.807139 | 0.674880 | 0.935787 | 0.711448 |
| [TaylorNet](methods/TaylorNet.md) | 0.806142 | 0.673785 | 0.936974 | 0.695611 |
| [＋ReMax 强化学习](modules/design.md#remax) | 0.805639 | 0.675191 | 0.933147 | 0.710137 |
| [TabR](methods/TabR.md) | 0.805628 | 0.669550 | 0.935559 | 0.638855 |
| [PMAE](methods/PMAE.md) | 0.805228 | 0.671635 | 0.935758 | 0.707205 |
| [＋scMAE 预训练](modules/design.md#scmae) | 0.805093 | 0.671210 | 0.933927 | 0.700497 |
| [CHAT-GNN](methods/CHAT-GNN.md) | 0.804820 | 0.674038 | 0.934900 | 0.701586 |
| [Polynormer](methods/Polynormer.md) | 0.804670 | 0.672828 | 0.939974 | 0.721568 |
| [＋scMAE 和 ReMax](modules/design.md#joint) | 0.803689 | 0.671428 | 0.932944 | 0.697482 |
| [Uniform](methods/catalog/early-Uniform.md) | 0.747388 | 0.604385 | 0.915007 | 0.614489 |
| **原版 LatentAdditive** | 0.806384 | 0.674470 | 0.934449 | 0.713165 |
| 基线 · 训练条件平均效应 | 0.447598 | −1.139946 | 0.637623 | −2.297972 |
| 基线 · 可见单靶训练均值 | 0.811095 | 0.669247 | 0.937983 | 0.643931 |
| 基线 · 双靶减搭档 | 0.548352 | 0.306101 | 0.574714 | −0.245515 |
| 基线 · 三靶减双靶 | 0.436118 | 0.003516 | 0.550160 | −2.024906 |
| 基线 · 三靶校正 | 0.509715 | −0.338096 | 0.531059 | −0.021179 |
| 基线 · 零效应 | — | −0.062139 | — | −9.283848 |

</details>

## 预测结果与训练曲线

[两个新模块与联合消融的 16 组图](modules/README.md#plots) · [查看第一组的预测与训练曲线](modules/groups/GSE90063-zero-p1.md)

| 数据与设置 | 三靶组合与单靶得分 | 图网络与集合改动 | 输入与预训练改动 |
| --- | --- | --- | --- |
| [GSE90063 零测](gallery/GSE90063-zero.md) | [第 1 组](results/triplets/GSE90063-zero-p1.md) · [第 2 组](results/triplets/GSE90063-zero-p2.md) · [第 3 组](results/triplets/GSE90063-zero-p3.md) · [第 4 组](results/triplets/GSE90063-zero-p4.md) | [第 1 组预测与曲线](gallery/plots/GSE90063-zero-p1-graph-s1905.png) | [第 1 组预测与曲线](gallery/plots/GSE90063-zero-p1-input-s1905.png) |
| [GSE90063 全测](gallery/GSE90063-full.md) | [第 1 组](results/triplets/GSE90063-full-p1.md) · [第 2 组](results/triplets/GSE90063-full-p2.md) · [第 3 组](results/triplets/GSE90063-full-p3.md) · [第 4 组](results/triplets/GSE90063-full-p4.md) | [第 1 组预测与曲线](gallery/plots/GSE90063-full-p1-graph-s1905.png) | [第 1 组预测与曲线](gallery/plots/GSE90063-full-p1-input-s1905.png) |
| [GSE211862 零测](gallery/GSE211862-zero.md) | [第 1 组](results/triplets/GSE211862-zero-p1.md) · [第 2 组](results/triplets/GSE211862-zero-p2.md) · [第 3 组](results/triplets/GSE211862-zero-p3.md) · [第 4 组](results/triplets/GSE211862-zero-p4.md) | [第 1 组预测与曲线](gallery/plots/GSE211862-zero-p1-graph-s1905.png) | [第 1 组预测与曲线](gallery/plots/GSE211862-zero-p1-input-s1905.png) |
| [GSE211862 全测](gallery/GSE211862-full.md) | [第 1 组](results/triplets/GSE211862-full-p1.md) · [第 2 组](results/triplets/GSE211862-full-p2.md) · [第 3 组](results/triplets/GSE211862-full-p3.md) · [第 4 组](results/triplets/GSE211862-full-p4.md) | [第 1 组预测与曲线](gallery/plots/GSE211862-full-p1-graph-s1905.png) | [第 1 组预测与曲线](gallery/plots/GSE211862-full-p1-input-s1905.png) |

[全部图集](gallery/README.md) · [每轮训练与验证记录](learning-curves/README.md) · [六个种子复核](results/seeds.md) · [四种组合和十六项对照](results/ablations.md)

## 数据与复算

历史九项沿用[原实验项目](https://github.com/myc961/latent-additive-recovery/tree/30554bcf9bbb400dde295086700486c5c6b4ecf1)的冻结结果与记录。新增 scMAE 和 ReMax 的[本次训练记录](modules/README.md)按同一划分另列。上周的[独立方法评分表](#previous-31)用于追溯来源。本页分数衡量各项改动加入 LatentAdditive 后的表现。

[细胞数与数据划分](protocol/README.md) · [评分和基线公式](results/formulas.md) · [实现与代码出处](training/README.md) · [逐靶分数与核验脚本](data/README.md) · [核验记录](VERIFICATION.md)

<a id="papers"></a>

## 方法与论文总表

[完整作者、论文题名和来源](methods/sources.md) · [逐项组合与拆分依据](methods/sources.md#configs)

[上周评分表](#previous-31)的“周末用途”一栏标出下列十项。第 11 项提供公共主干，其余九项分别启发了不同实验。🟧 标出本周新引入的两篇论文，未计入上周 31 项。下表列出每项思路对应的配置。是否提高分数，要看该配置与配对对照的实测差值。

| 原项目编号与方法 | 原论文 | 这次怎么用 | 本项目配置 |
| --- | --- | --- | --- |
| 🟦 [01 ReMasker](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/ReMasker.md) | [Du 等，2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/258d234a229d1612a565f9d9a63e3e80-Abstract-Conference.html) | 遮挡部分表达值，先训练网络恢复被遮挡的值，再微调 | [Mask](methods/catalog/early-Mask.md) |
| 🟦 [02 PMAE](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/PMAE.md) | [Kim 等，2025](https://ojs.aaai.org/index.php/AAAI/article/view/33967) | 对同批次条件效应做掩码和特征混合，另测加入坐标校正头的版本 | [PMAE](methods/catalog/early-PMAE.md)、[PMAE_INR](methods/catalog/early-PMAE_INR.md) |
| 🟦 [03 TabINR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabINR.md) | [Ochs 等，2025](https://arxiv.org/abs/2510.01136) | 用训练特征和基因嵌入预测残差，比较有无正弦激活、基因标识和差分特征 | [INR](methods/catalog/INR.md)、[CHAT-GNN_INR](methods/catalog/CHAT-GNN_INR.md) |
| 🟦 [04 Polynormer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/Polynormer.md) | [Deng 等，2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ff87ac8f2f86bd471e25bed6eb69d77-Abstract-Conference.html) | 在八个扰动条件组成的图上结合局部乘性注意力和全图线性注意力 | [Polynormer](methods/catalog/early-Polynormer.md)、[Polynormer_INR](methods/catalog/early-Polynormer_INR.md) |
| 🟦 [05 CHAT-GNN](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/CHAT-GNN.md) | [Karabulut 与 Baytaş，2024](https://ieeexplore.ieee.org/document/10884168) | 按通道汇总邻居信息，比较真实连边、重连和仅保留自身的条件图 | [CHAT-GNN](methods/catalog/CHAT-GNN.md)、[CHAT-GNN_Rewired](methods/catalog/CHAT-GNN_Rewired.md)、[CHAT-GNN_Self](methods/catalog/CHAT-GNN_Self.md) |
| 🟦 [06 TaylorNet](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TaylorNet.md) | [Xu 等，2024](https://doi.org/10.1016/j.neucom.2024.128358) | 用图拉普拉斯的不同阶数表示条件之间的关系 | [TaylorNet](methods/catalog/early-TaylorNet.md)、[TaylorNet_INR](methods/catalog/early-TaylorNet_INR.md) |
| 🟦 [07 RealMLP](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/RealMLP.md) | [Holzmüller 等，2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/2ee1c87245956e3eaa71aaba5f5753eb-Abstract-Conference.html) | 在对照编码前给各基因增加可学习的缩放系数 | [Scale](methods/catalog/early-Scale.md)、[DeepScale](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/early-DeepScale.md) |
| 🟦 [08 TabR](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/TabR.md) | [Gorishniy 等，2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/4ef594af0d9a519db8fb292452c461fa-Abstract-Conference.html) | 用训练特征检索相近样本，距离与筛选规则由项目设定 | [Retrieval](methods/catalog/early-Retrieval.md) |
| 🟦 [11 PerturBench LatentAdditive](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/LatentAdditive.md) | [Wu 等，2025](https://papers.nips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html) | 共同起点。分别编码对照与扰动，将两者相加后解码 | [Base](methods/catalog/Base.md) |
| 🟦 [18 Set Transformer](https://github.com/myc961/triplet-single-target-recovery-31/blob/242a016964e19dfebd79205663b4f61af85b877a/learning-curves/methods/SetTransformer.md) | [Lee 等，2019](https://proceedings.mlr.press/v97/lee19d.html) | 对活跃靶点做自注意力，或让查询靶读取条件集合中的信息 | [GateSet](methods/catalog/early-GateSet.md)、[Set001](https://github.com/myc961/latent-additive-recovery/blob/30554bcf9bbb400dde295086700486c5c6b4ecf1/methods/catalog/Set001.md) |
| 🟧 新增 scMAE | [Fang 等，2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10832357/) | 同批次替换与位置检测，预训练表达编码器 | [scMAE](modules/design.md#scmae) |
| 🟧 新增 ReMax | [Li 等，2024](https://proceedings.mlr.press/v235/li24cd.html) | 用最高概率候选作采样奖励参照 | [ReMax](modules/design.md#remax) · [联合配置](modules/design.md#joint) |

[本次论文题名及发表信息](methods/README.md) · [逐项查看原项目配置和代码](methods/catalog/README.md)

<a id="recent"></a>

[六篇近五年文章及适用条件](methods/recent.md) · [后续可检验的内层留出方案](methods/recent.md#proxy)
