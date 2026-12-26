---
title: Những thừa số từ không khí
source: content/P4-chemical-kinetics/07-counting-collisions/06-factors-from-the-air.md
source_hash: 3ea1d2fd
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Mọi con số đều in sẵn ở đây. Bạn cần một máy tính bỏ túi hoặc một chương trình nhỏ, và một giờ.

## Câu hỏi

Những chất khí này còn phải biết thêm bao nhiêu điều mà các quả cầu không biết? Bạn có các định luật đo được của bảy cặp khí trong không khí. Bạn tính các cuộc gặp, tìm ra bảy thừa số không gian, rồi hỏi xem sự khác nhau nào giữa chúng là có thật.

Trước hết hãy viết điều này ra: tôi chờ thừa số *nhỏ nhất* ở cặp ______, vì ______.

::: lab lab:hit-factors-from-the-air (Những thừa số từ không khí) {kind=data data=air-factors-2004}

**Các con số từ đâu ra.** Một nhóm của IUPAC so mọi phép đo của những phản ứng như thế và in ra một định luật được khuyên dùng cho mỗi phản ứng [@atkinson2004]. Định luật ấy là $k = A\,\mathrm{e}^{-B/T}$, với $B = E_\mathrm{a}/R$ tính bằng kelvin. Nhóm ấy cũng nói họ chắc chắn đến đâu. Số $\Delta\log k$ là độ không đảm bảo của $\log_{10}k$ ở 298 K, và $\Delta B$ là độ không đảm bảo của $B$.

| Cặp | $A$ | $B$, K | Khoảng, K | $\Delta\log k$ | $\Delta B$, K |
| --- | --- | --- | --- | --- | --- |
| $\ce{O + O3}$ | $8{,}0 \times 10^{-12}$ | 2060 | 200 đến 400 | 0,08 | 200 |
| $\ce{O + H2O2}$ | $1{,}4 \times 10^{-12}$ | 2000 | 280 đến 390 | 0,3 | 1000 |
| $\ce{HO + H2}$ | $7{,}7 \times 10^{-12}$ | 2100 | 200 đến 450 | 0,1 | 200 |
| $\ce{HO + NH3}$ | $3{,}5 \times 10^{-12}$ | 925 | 230 đến 450 | 0,1 | 200 |
| $\ce{HO + O3}$ | $1{,}7 \times 10^{-12}$ | 940 | 220 đến 450 | 0,15 | 300 |
| $\ce{NO + O3}$ | $1{,}4 \times 10^{-12}$ | 1310 | 195 đến 308 | 0,08 | 200 |
| $\ce{NO2 + O3}$ | $1{,}4 \times 10^{-13}$ | 2470 | 230 đến 360 | 0,06 | 150 |

Mọi $A$ tính bằng $\mathrm{cm^3}$ trên phân tử và giây.

:::

## Phân tích

1. **Mọi cuộc gặp.** Tính $m_\mathrm{r}$, $\bar v_\mathrm{r}$ ở 298 K và $\sigma\bar v_\mathrm{r}$ cho mỗi cặp, với $\sigma = 0{,}35\ \mathrm{nm}^2$ cho tất cả. Hãy cẩn thận với các đơn vị: 0,35 nm² là $3{,}5 \times 10^{-15}\ \mathrm{cm}^2$, và tốc độ phải tính bằng cm/s.
2. **Thừa số.** Tính $P = A/(\sqrt{\mathrm{e}}\,\sigma\bar v_\mathrm{r})$.
3. **Độ không đảm bảo của nó.** $A$ không được đo. Nó được tính ra từ $k$ ở 298 K và từ độ dốc, $\ln A = \ln k + B/T$. Vậy độ không đảm bảo của $\ln A$ là
$$ u_{\ln A} = \sqrt{(\qty{2.303}{}\,\Delta\log k)^2 + (\Delta B/298\ \mathrm{K})^2}. $$ {#eq:hit-air-uncertainty}
Hãy tính $\mathrm{e}^{u}$, tức thừa số mà $A$ có thể lớn quá hoặc nhỏ quá.
4. **Đổi lựa chọn.** Tăng gấp đôi tiết diện. Những câu nào của bạn vẫn đúng?

::: figure fig:hit-lab {fig=p4-07-data-lab-air width=1}
Bảy thừa số $A$ đo được với độ không đảm bảo của chúng, đặt cạnh đường $\sqrt{\mathrm{e}}\,\sigma\bar v_\mathrm{r}$ của các quả cầu. Quãng đường từ đường ấy xuống đến một điểm là thừa số không gian. Có một thanh dài hơn những thanh kia rất nhiều.
:::

## So sánh

Đây là các con số của chúng tôi. Hãy làm xong phần của bạn rồi mới xem.

| Cặp | $\bar v_\mathrm{r}$, m/s | $\sigma\bar v_\mathrm{r}$, $10^{-10}\ \mathrm{cm^3/s}$ | Phần ở 298 K | $P$ | $A$ chắc chắn đến một thừa số |
| --- | --- | --- | --- | --- | --- |
| $\ce{O + O3}$ | 725 | 2,5 | 0,0016 | 0,019 | 2,0 |
| $\ce{O + H2O2}$ | 762 | 2,7 | 0,0020 | 0,003 | 31 |
| $\ce{HO + H2}$ | 1870 | 6,5 | 0,0014 | 0,007 | 2,0 |
| $\ce{HO + NH3}$ | 861 | 3,0 | 0,074 | 0,007 | 2,0 |
| $\ce{HO + O3}$ | 709 | 2,5 | 0,070 | 0,004 | 2,9 |
| $\ce{NO + O3}$ | 585 | 2,0 | 0,020 | 0,004 | 2,0 |
| $\ce{NO2 + O3}$ | 518 | 1,8 | 0,0004 | 0,0005 | 1,7 |

**Dữ liệu loại bỏ điều gì.** Cả bảy thừa số đều nhỏ hơn 1, và khoảng cách đến 1 lớn hơn độ không đảm bảo của chúng. Tăng gấp đôi tiết diện thì chúng còn nhỏ hơn nữa. Vậy trong bảng này không có cặp nào cư xử như hai quả cầu. Và $\ce{NO2 + O3}$ đứng riêng ra: thừa số của nó nhỏ hơn 40 lần so với thừa số của $\ce{O + O3}$, tức một nguyên tử tự do gặp cùng phân tử ấy. Không cách chọn kích thước nào giải thích được con số 40, vì diện tích của các phân tử nhỏ khác nhau chưa đến ba lần.

**Chúng không nói được điều gì.** Hai cặp $\ce{HO + H2}$ và $\ce{HO + NH3}$ có cùng một $P$ trong giới hạn độ không đảm bảo, và hai cặp $\ce{HO + O3}$ và $\ce{NO + O3}$ cũng vậy. Đừng dựng một câu chuyện từ 0,0042 so với 0,0041. Với $\ce{O + H2O2}$, người ta chỉ biết thừa số nằm giữa $10^{-4}$ và $10^{-1}$. Lí do là độ dốc của nó, có độ không đảm bảo bằng một nửa chính nó. Và cái bảng không nói *vì sao* một thừa số lại nhỏ. Người ta rất muốn nói "$\ce{NO2}$ có ba nguyên tử, còn một nguyên tử O thì không có phía nào sai". Câu ấy khớp. Nhưng với bảy cặp và chừng ấy câu chuyện thì lúc nào cũng có cái gì đó khớp.

Còn một điều nữa để thấy: bạn đã chờ cặp nào ở dưới cùng? Nhiều người chọn cặp có hydrogen nhẹ, vì nó khác những cặp kia quá. Nhưng khối lượng nhẹ đã nằm trong $\bar v_\mathrm{r}$ rồi. Nó làm các cuộc gặp thường xuyên hơn và không đụng đến $P$.
