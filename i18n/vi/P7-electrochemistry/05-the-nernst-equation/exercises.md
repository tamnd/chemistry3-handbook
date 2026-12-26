---
title: Bài tập
source: content/P7-electrochemistry/05-the-nernst-equation/exercises.md
source_hash: 40ef8b47
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn cần $RT/F = \qty{25.693}{mV}$ và 59,16 mV cho một hệ số mười ở 25 °C. Đám mây có $\ln\gamma = -z_\mathrm{B}^2\,1{,}175\sqrt{I_m}/(1 + 1{,}64\sqrt{I_m})$ với cỡ ion 0,50 nm. Nếu không nói gì khác, hãy lấy 25 °C, và đọc hoạt độ như nồng độ chia cho 1 mol/L. Mọi cái pin ở đây đều là pin trên giấy.

## Bài ngắn {#sec:nst-short-ones}

::: exercise exr:nst-three-temperatures {level=1 kind=computation}
Hệ số mười cho một electron lớn bao nhiêu trong một con sông lạnh 5 °C, trong máu 37 °C và trong một bể nóng 80 °C? Một điện cực pH được chỉnh ở 25 °C rồi đặt vào bể nóng. Tính từ pH 7, điện áp của nó thay đổi 210 mV. pH lệch 7 bao nhiêu đơn vị? Người lấy 59 mV sẽ nói bao nhiêu?
:::

::: exercise exr:nst-rare-copper {level=1 kind=computation}
Một lá đồng đứng trong nước có $\ce{Cu^2+}$ với hoạt độ $1{,}0\times10^{-6}$. Thế của nó bằng bao nhiêu, nếu $E^\circ = \qty{0.340}{V}$? Nếu ion đồng nhiều lên một trăm lần thì sao? Nếu lá đồng lớn lên một trăm lần thì sao?
:::

::: exercise exr:nst-count-the-electrons {level=1 kind=data views=true}
Người ta đo ba cặp chưa biết ở 25 °C. Với mỗi cặp, tỉ số của hai dạng đi từ 1 đến 1000, và thế dời đi 177 mV, 89 mV và 59 mV. Mỗi cặp chuyển bao nhiêu electron? Hãy vẽ ba đường theo $\lg(a_\text{ox}/a_\text{red})$, tất cả đi qua cùng một điểm. Bên cạnh mỗi đường, hãy viết định luật của nó.
:::

::: exercise exr:nst-pressure-of-hydrogen {level=1 kind=computation}
Một điện cực hydrogen đứng trong acid có hoạt độ bằng một. (Khí này chỉ có trên giấy.) Thế của nó bằng bao nhiêu với hydrogen 100 bar? Bằng bao nhiêu với 1 atm, tức là 1,01325 bar? Hydrogen đã sủi qua nước ở 25 °C thì chứa 3,17 kPa hơi nước trong 101,3 kPa. Điều này làm gì với thế? Với một đồng hồ chỉ đến 0,1 mV, bạn nhận ra trường hợp nào trong ba trường hợp?
:::

::: exercise exr:nst-chloride-meter {level=1 kind=computation}
Một sợi dây bạc có silver chloride, $E^\circ = \qty{0.222}{V}$, là một máy đo chloride. Nó chỉ bao nhiêu ở 0,10 và ở 0,0010 mol/L? Trong một mẫu nước, nó chỉ 0,341 V. Mẫu ấy có bao nhiêu chloride? Nếu điện áp sai 1 mV thì câu trả lời của bạn sai bao nhiêu phần trăm?
:::

## Mỗi bài hai ý {#sec:nst-two-ideas}

::: exercise exr:nst-three-hundredths {level=2 kind=computation}
Bảng số năm 1954 không có hàng 0,030 mol/kg. Hãy dự đoán điện áp của cái pin hydrogen và silver chloride ở 25 °C: không có đám mây, với định luật giới hạn, và với cỡ ion 0,50 nm. Bạn nộp số nào, và nộp bao nhiêu chữ số của nó? Hãy dùng bảng ở @sec:nst-four-theories để nói độ không đảm bảo của bạn.
:::

::: exercise exr:nst-silver-bromide {level=2 kind=computation}
Từ 0,799 V và 0,073 V, hãy tìm $K_\mathrm{sp}$ của silver bromide. Có bao nhiêu chất này tan trong một lít nước sạch, tính bằng µg? Có bao nhiêu tan trong potassium bromide 0,010 mol/kg, không kể và có kể đám mây? Khối lượng mol là 188 g/mol.
:::

::: exercise exr:nst-hold-by-ammonia {level=2 kind=computation}
Một lá bạc đứng trong nước có tổng cộng 0,010 mol/L bạc và 1,00 mol/L ammonia. (Chỉ trên giấy: @sec:hold-the-metal nói vì sao.) Lá bạc có 0,250 V. Hoạt độ của $\ce{Ag+}$ tự do bằng bao nhiêu? Mỗi ion bạc gắn hai phân tử ammonia. Hãy tìm hằng số $K$ của $\ce{Ag+ + 2NH3 <=> Ag(NH3)2+}$. So với $10^{7{,}24}$ của Tập P2.
:::

::: exercise exr:nst-oxygen-and-acid {level=2 kind=computation}
**Các vôn ở đâu?** Oxygen nhận electron theo $\ce{O2 + 4H+ + 4e- -> 2H2O}$ với $E^\circ = \qty{1.229}{V}$. Thế của nó bằng bao nhiêu trong nước pH 7 có không khí, ở đó oxygen có 0,21 bar? Điện áp của một cái pin với hydrogen 1 bar trong cùng nước ấy bằng bao nhiêu? Chứng tỏ rằng pH triệt tiêu trong pin. Vậy 0,41 V của mỗi điện cực đã đi đâu?
:::

::: exercise exr:nst-eight-protons {level=2 kind=derivation}
Permanganate nhận electron theo $\ce{MnO4- + 8H+ + 5e- -> Mn^2+ + 4H2O}$. Chứng tỏ rằng thế của nó giảm $\frac{8}{5}\times\qty{59.2}{mV}$ cho mỗi đơn vị pH. Từ pH 0 đến pH 3, nó mất bao nhiêu? Nửa phản ứng của hai loại ion sắt không có proton nào. Trên đường đi ấy, điện áp giữa hai cặp co lại bao nhiêu, nếu mọi thứ khác không đổi?
:::

::: exercise exr:nst-two-silver-strips {level=2 kind=data views=true}
@fig:nst-problem-two-strips cho thấy một cái pin có hai lá bạc. Bên trái là silver nitrate, 0,010 mol/kg, bên phải là potassium iodide, 0,010 mol/kg, với một lớp phủ silver iodide. Đồng hồ chỉ −709 mV. Ở đây ta bỏ qua điện áp của cây cầu. Hãy viết thế của mỗi lá theo ion của chính nó. Rồi tìm $K_\mathrm{sp}$ của silver iodide, không kể và có kể đám mây. Vì sao ở đây *đám mây* được tính hai lần?
:::

::: figure fig:nst-problem-two-strips {fig=p7-05-problem-two-strips width=0.8}
Hai lá của cùng một kim loại trong hai dung dịch, cho bài tập ở trên. Hình vẽ không đúng tỉ lệ.
:::

## Bài dài {#sec:nst-longer-ones}

::: exercise exr:nst-size-from-two-rows {level=3 kind=data}
Chỉ lấy hai hàng ở 25 °C: 579,09 mV ở 0,001 mol/kg và 352,33 mV ở 0,1. Tính $E^\circ$ từ mỗi hàng, cho các cỡ ion 0,40; 0,50; 0,60 và 0,70 nm. Vẽ cả hai theo cỡ ion. Chúng cắt nhau ở đâu? Cho biết $a$ và $E^\circ$. Trong hai hàng, hàng nào giữ $E^\circ$, và hàng nào giữ cỡ ion?
:::

::: exercise exr:nst-one-mole {level=3 kind=computation}
Dự đoán điện áp của cái pin ở 1 mol/kg, 25 °C, không có đám mây, với định luật giới hạn, với cỡ ion 0,50 nm và với công thức Davies, $\lg\gamma = -0{,}509\,(\sqrt m/(1+\sqrt m) - 0{,}30\,m)$. Ở đó bảng số có $\gamma_\pm = 0{,}811$ [@hamer1972]. Thuyết nào gần nhất? Bạn có tin nó ở 2 mol/kg không? Ngoài chỗ sai ở một điểm, bạn phải biết gì về một thuyết?
:::

::: exercise exr:nst-best-place {level=3 kind=derivation}
Bạn muốn có $E^\circ$ từ một cái pin với nồng độ molan $m$. Trong nước có một vết acid $\delta$ mà ta không biết. Cỡ của ion chỉ biết đến $\pm\Delta a$. Chứng tỏ rằng với acid loãng, hai chỗ sai vào khoảng $\frac{2RT}{F}\frac{\delta}{m}$ và $\frac{2RT}{F}AB\,\Delta a\,m$. Ở $m$ nào thì tổng của chúng nhỏ nhất? Hãy tính nó cho $\delta = 2\times10^{-6}$ mol/kg và $\Delta a = \qty{0.1}{nm}$. Bạn được lợi gì nếu nước sạch hơn mười lần?
:::

::: exercise exr:nst-other-halide {level=3 kind=data}
Một người bạn đo cái pin với silver *bromide* và hydrobromic acid ở 25 °C, và được 394,8; 349,0 và 314,7 mV ở 0,002; 0,005 và 0,010 mol/kg. (Các số này là tự nghĩ ra, với chỗ sai 0,05 mV.) Hãy tính phần còn lại $E'$ của mỗi hàng với định luật giới hạn. Vẽ chúng theo $m$ và đi đến mép. Làm lại với cỡ ion 0,50 nm. $E^\circ$ bằng bao nhiêu, và bạn chắc đến đâu? Người bạn phải đổi gì trong hình của @fig:nst-two-borders?
:::
