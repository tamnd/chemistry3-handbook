---
title: Thuỷ ngân nói sự thật
source: content/P6-statistical-thermodynamics/04-a-gas-from-its-mass/05-mercury-tells-the-truth.md
source_hash: b34403b7
translator: agent:vi-2026-12
reviewed_by: ""
---

Một phép thử cần hai con đường không dùng chung con số nào. Thuỷ ngân có hai con đường ấy. Đây là một kim loại, nên người ta đã đo nhiệt dung của nó từ vùng lạnh trở lên. Và hơi thuỷ ngân gồm các nguyên tử riêng lẻ, nên bạn tính được entropy của hơi từ khối lượng.

## Hai con đường đến một chất lỏng {#sec:mon-two-roads}

Ta hỏi entropy của thuỷ ngân lỏng ở −38,88 °C. Đó là điểm nóng chảy của thuỷ ngân.

*Con đường đi lên* chỉ dùng một dây đốt. Người ta làm lạnh thuỷ ngân rắn xuống 3 K rồi đo nhiệt dung trên đường đi lên. Diện tích dưới đường $C/T$ cho entropy của chất rắn ở điểm nóng chảy. Rồi kim loại nóng chảy và nhận nhiệt nóng chảy. Đó là con đường của P3 (@def:low-standard-entropy).

*Con đường đi xuống* bắt đầu ở hơi, tại điểm sôi. Ở đó, công thức cho entropy của khí. Rồi hơi hoá lỏng, và entropy giảm một lượng bằng nhiệt chia cho nhiệt độ. Rồi chất lỏng nguội xuống điểm nóng chảy, và entropy giảm thêm một lần nữa.

::: figure fig:mon-two-roads {fig=p6-04-two-roads-to-mercury width=1}
Hai con đường đến cùng một chất lỏng. Từ dưới lên: nhiệt dung của chất rắn và nhiệt nóng chảy. Từ trên xuống: công thức cho hơi, nhiệt hoá hơi, và sự nguội đi của chất lỏng.
:::

Năm 1951, Douglas, Ball và Ginnings ở Cục Tiêu chuẩn Quốc gia Hoa Kì đo nhiệt dung của thuỷ ngân lỏng và ghép mọi thứ lại [@douglas1951]. Các con số trong mục này là của họ. (Họ dùng calo. Chúng tôi đổi với 4,184 J.)

Có một bước phải cẩn thận, nếu không phép thử thành vô nghĩa. Bạn biết nhiệt hoá hơi từ đâu? Nếu ai đó đã tính nó bằng công thức cho chất khí thì bạn lại so sánh công thức với chính nó. Vậy hãy lấy nó từ một áp kế. Ba người đã đo xem thuỷ ngân sôi ở nhiệt độ nào dưới các áp suất khác nhau, từ 349 đến 362 °C. Các tác giả lấy phương trình của ba người ấy và tin áp suất ở điểm sôi đến 0,03 %. Phương trình Clapeyron biến độ dốc của nó thành nhiệt (@der:ice-clapeyron), và trong phương trình này không có $h$.

::: example ex:mon-mercury (Con đường đi xuống)
*Chất khí.* Thuỷ ngân sôi ở $\qty{629.73}{K}$ dưới một atmôtphe. Một nguyên tử có 200,59 u. Với @eq:mon-wavelength, $\Lambda = \qty{4.91}{pm}$, và
$$ S_\text{khí} = \qty{8.3145}{J/(mol.K)}\times\left(\ln(\qty{7.24}{}\times10^{8}) + \qty{2.5}{}\right) = \qty{190.4}{J/(mol.K)}. $$

*Bước nhảy.* Gần điểm sôi, áp suất hơi tăng 13,68 mmHg cho mỗi kelvin. Với hơi lí tưởng, entropy hoá hơi là
$$ \frac{\Delta H}{T} = \frac{RT}{p}\,\frac{\mathrm{d}p}{\mathrm{d}T} = \qty{8.3145}{J/(mol.K)}\times\frac{\qty{629.73}{K}}{\qty{760}{mmHg}}\times\qty{13.68}{mmHg/K} = \qty{94.2}{J/(mol.K)}. $$
Các tác giả đã hiệu chỉnh nó cho chất lỏng, vì chất lỏng cũng có thể tích, và cho hơi, vì hơi không lí tưởng. Họ được 94,10.

*Sự nguội đi.* Từ 356,58 °C xuống −38,88 °C, chất lỏng nhả ra 27,24 J/(K mol). Đó là một diện tích dưới đường nhiệt dung đo được.

*Chất lỏng.* $190{,}40 - 94{,}10 - 27{,}24 = 69{,}06$ J/(K mol).

*Nhìn lại.* Không có gì từ phía dưới điểm nóng chảy được đưa vào. Dòng đầu không có dây đốt nào, và hai dòng kia không có $h$.
:::

Còn con đường đi lên? Nhiệt dung của thuỷ ngân rắn cho 60,0 J/(K mol), và sự nóng chảy thêm 10,0. Cộng lại là 69,96 J/(K mol).

::: figure fig:mon-mercury-table {fig=p6-04-mercury-in-numbers width=1}
Hai con đường, từng dòng một, tính bằng J/(K mol). Chúng gặp nhau trong phạm vi 0,9.
:::

*Một bên là khối lượng của một nguyên tử và hằng số Planck, bên kia là một dây đốt trong giá lạnh: 69,1 và 70,0.* Chỗ chênh lệch là một phần hai trăm entropy của chất khí. Hãy nghĩ xem phép đếm sai thì hỏng những gì. Nếu các nguyên tử của chất khí có tên, còn tinh thể vẫn tính là một cách, thì con đường đi xuống sẽ trượt đi hơn 400. Nếu ô của chất khí lớn gấp đôi thì trượt đi 5,8. Các phép đo nhiệt sẽ thấy ngay.

## Ai sai một đơn vị? {#sec:mon-who-is-wrong}

Hai con số không hoàn toàn khớp nhau. Đừng giấu điều này. Hãy tìm chỗ yếu.

::: figure fig:mon-who-is-wrong {fig=p6-04-who-is-wrong-by-one width=1}
Khoảng hở giữa hai con đường, bên cạnh những thay đổi mà từng sai số riêng sẽ gây ra. Độ lớn của sai số trong mỗi trường hợp là do chúng tôi chọn; riêng số thứ nhất là ước lượng của các tác giả.
:::

@fig:mon-who-is-wrong có những chỗ đáng ngờ. Các tác giả nói kết quả của họ không lệch quá vài phần trăm của một calo, *nếu* phương trình của áp suất hơi tốt đúng như những người làm ra nó nói. Độ dốc của áp suất hơi phải sai đến một phần trăm mới đủ. Con đường đi lên đi qua các nhiệt dung từ 3 K đến 234 K, do nhiều người đo. Các tác giả nghĩ sai số có nhiều khả năng nằm ở đó hơn, trong các nhiệt dung ở nhiệt độ thấp. *Chúng tôi không phân xử được.* Có một bài báo về sau, về nhiệt dung của thuỷ ngân từ 15 K trở lên [@busey1953], nhưng chúng tôi chỉ biết tên bài. @lab:mon-mercury-two-roads cho bạn các con số, và bạn có thể tự tay vặn từng núm.

Khi hai con đường đã nối với nhau, công thức còn làm được điều mà không áp kế nào làm nổi vào năm 1951. Chất lỏng ở −38,88 °C có entropy đã biết, và hơi ở mỗi áp suất cũng thế. Khi cân bằng, nhiệt hoá hơi nối hai bên lại. Từ đó ra áp suất phía trên kim loại trong cái nhiệt kế lạnh: 0,0003 Pa, với $9\times10^{10}$ nguyên tử trong mỗi xentimét khối. Chúng cách nhau hai phần nghìn milimét. Đó chính là lớp hơi loãng ở những trang đầu. Bây giờ bạn thấy rằng con số ấy là *tính ra*, và không thể là một phép thử.

::: check chk:mon-another-metal
Bạn muốn làm cũng phép thử này với kẽm, vì hơi kẽm cũng gồm các nguyên tử riêng lẻ. Bạn cần những tấm thẻ nào trong @fig:mon-check-zinc cho con đường đi xuống, và những tấm nào cho con đường đi lên? Những tấm nào bạn không cần?
:::

::: figure fig:mon-check-zinc {fig=p6-04-check-vapour-of-another-metal width=1}
Tám tấm thẻ ghi những thứ bạn tìm được trong thư viện. Vài thứ trong đó không cần đến.
:::

## Chỗ phép đếm hỏng {#sec:mon-where-it-fails}

Công thức có một chỗ yếu, và ta biết rõ điều đó khi đặt nó vào: $q/N$ phải lớn. Điều gì làm cho thương ấy nhỏ? Nguyên tử nhẹ, nhiệt độ thấp và sự đông đúc.

::: example ex:mon-where-it-fails (Helium lạnh dần)
Helium ở 1 atm. Thương $q/N = kT/(p\Lambda^3)$ tăng theo $T^{5/2}$.

| Nhiệt độ tính bằng K | 300 | 100 | 20 | 4,22 |
| --------------------- | ------: | ------: | ------: | ------: |
| $q/N$ của helium | 320 000 | 20 500 | 367 | 7,5 |

Cột cuối là điểm sôi. Ở đó một nguyên tử chỉ có bảy hay tám trạng thái. Sóng của nó dài 425 pm, và theo định luật chất khí thì nguyên tử kế bên cách 830 pm.

*Nhìn lại.* Hãy so sánh với argon ở điểm sôi *của argon*, 87,30 K. Mỗi nguyên tử có 460 000 trạng thái. Vậy khi còn là chất khí, argon không bao giờ gặp rắc rối. Nó hoá lỏng từ lâu trước đó.
:::

::: figure fig:mon-fails {fig=p6-04-where-the-count-fails width=1}
Số trạng thái cho mỗi nguyên tử hoặc phân tử theo nhiệt độ, của bốn chất khí ở 1 atm. Mỗi đường bắt đầu ở điểm sôi. Quy tắc đòi một trăm trở lên.
:::

::: figure fig:mon-crowd {fig=p6-04-crowd-of-waves width=1}
Argon ở 87 K và helium ở 4,2 K, mỗi khí ở 1 atm. Mỗi nguyên tử được vẽ kèm một cái đĩa rộng bằng bước sóng nhiệt của mình, cùng một thang. Vị trí các nguyên tử là do chúng tôi đặt ra.
:::

Trong @fig:mon-crowd, sóng của helium rộng bằng nửa đường đến nguyên tử kế bên. Khi ấy, hai nguyên tử làm gì lúc gặp nhau ở một trạng thái trở thành điều quan trọng. Đây là chỗ hai luật của các hộp rẽ ra hai ngả. Với helium và hydrogen, đó là một phần hiệu chỉnh nhỏ cho chất khí. (Một phần hiệu chỉnh lớn hơn là các nguyên tử lạnh hút nhau. Chương 10 nói về nó.)

Có một chất khí mà công thức hỏng ngay, cả khi nóng. Các electron trong một miếng đồng chuyển động tự do, và có $8{,}5\times10^{22}$ electron trong mỗi xentimét khối (@ex:met-electrons-in-a-gram). Nhưng một electron nhẹ hơn một nguyên tử argon 73 000 lần. Sóng của nó ở 25 °C dài 4,3 nm. Mỗi electron chỉ có 0,0003 trạng thái dưới $kT$. Hai electron không bao giờ ở chung một trạng thái. Vậy chúng phải lên những trạng thái có năng lượng lớn hơn $kT$ rất nhiều, và ở lại đó. @exr:mon-electrons xem xét chúng.

Và công thức còn hỏng trong một trường hợp nữa, vì một lí do khác. Phân tử không chỉ bay. Nó quay và nó dao động. Với $\ce{N2}$, công thức cho 150,4 J/(K mol), còn các bảng số ghi 191,6. Phần 41 còn thiếu là chương sau.
