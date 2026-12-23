---
title: Một proton giá bao nhiêu
source: content/P2-general-chemistry-reactions-and-energy/08-give-a-proton-take-a-proton/08-what-a-proton-costs.md
source_hash: 2710dbf6
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây và một máy tính bỏ túi có phím $\ln$, sau đó là giấy kẻ ô hoặc một bảng tính. Hai chương trình, chạy lần lượt, đã gõ bảng này từ ảnh chụp trang in, và hai lần gõ khớp nhau. Chưa có người nào so bảng với bài báo.

## Câu hỏi

Bạn làm ấm một dung dịch ammonium chloride. Ion ammonium có buông proton của mình dễ hơn không, và việc đó tốn bao nhiêu nhiệt? Năm 1949, Roger Bates và Gladys Pinching trả lời câu hỏi này ở Cục Tiêu chuẩn Quốc gia Mỹ tại Washington [@bates1949]. Họ cho vào một bình thuỷ tinh ammonia và một lượng ammonium chloride bằng như thế, rồi đọc điện áp giữa hai điện cực (@fig:pro-glass-cell). Điện áp thì đọc được đến một phần trăm nghìn vôn, nên các con số của họ có bốn chữ số sau dấu phẩy. Vì sao một điện áp lại biết về ion oxonium, Chương 11 sẽ nói.

::: figure fig:pro-glass-cell {fig=p2-08-glass-cell width=1}
Ý tưởng của phép đo, không phải bản vẽ lại dụng cụ năm 1949. Bể nước giữ cho cả bình có cùng một nhiệt độ trong lúc đọc.
:::

::: lab lab:pro-ammonium (Bảng số năm 1949) {kind=data data=bates-pinching-1949}

Mọi việc ở đây chỉ làm với các con số. Bạn không cần đến ammonia.

**Bảng số.** Phản ứng của $K_\mathrm{a}$ là $\ce{NH4+ + H2O <=> NH3 + H3O+}$. Phản ứng của $K_\mathrm{b}$ là $\ce{NH3 + H2O <=> NH4+ + OH-}$.

| $\theta$, °C | $\mathrm{p}K_\mathrm{a}$ | độ không đảm bảo | $\mathrm{p}K_\mathrm{b}$ |
| --- | --- | --- | --- |
| 0 | 10,0813 | 0,0009 | 4,862 |
| 5 | 9,9040 | 0,0010 | 4,830 |
| 10 | 9,7306 | 0,0010 | 4,804 |
| 15 | 9,5641 | 0,0011 | 4,782 |
| 20 | 9,4002 | 0,0007 | 4,767 |
| 25 | 9,2449 | 0,0010 | 4,751 |
| 30 | 9,0926 | 0,0012 | 4,740 |
| 35 | 8,9466 | 0,0009 | 4,733 |
| 40 | 8,8047 | 0,0007 | 4,730 |
| 45 | 8,6700 | 0,0008 | 4,726 |
| 50 | 8,5387 | 0,0011 | 4,723 |

@fig:pro-ammonium-pk vẽ cả hai cột. Hãy nhìn hình một phút rồi mới tính. Một trong hai cột hầu như không để ý đến nhiệt độ.

::: figure fig:pro-ammonium-pk {fig=p2-08-ammonium-pk width=1}
Ion ammonium với vai acid, và ammonia với vai base [@bates1949, Table 3]. Từ 0 đến 50 °C, acid mạnh lên 35 lần, còn base mạnh lên 1,4 lần.
:::

**Việc của bạn.**

1. **Nó giảm thế nào.** Từ 0 đến 10 °C, $\mathrm{p}K_\mathrm{a}$ giảm bao nhiêu, và từ 40 đến 50 °C thì giảm bao nhiêu? Đồ thị theo $\theta$ có phải là đường thẳng không?
2. **Một trục tốt hơn.** Tính $1/T$ và $\ln K_\mathrm{a} = -2{,}3026\,\mathrm{p}K_\mathrm{a}$ cho mỗi hàng. Với 25 °C bạn phải được \qty{3.3540e-3}{1/K} và $-21{,}287$. Vẽ đại lượng này theo đại lượng kia.
3. **Nhiệt.** Khớp một đường thẳng. Độ dốc của nó là $-\Delta_\mathrm{r}H/R$. Cho $\Delta_\mathrm{r}H$ cùng sai số chuẩn của nó. Nếu làm bằng tay, hãy đặt một cái thước đi qua các điểm rồi đọc hai đầu của đường thẳng.
4. **Phần còn lại.** Với mỗi hàng, tính xem $\mathrm{p}K_\mathrm{a}$ cách đường thẳng của bạn bao xa. So sánh với cột thứ ba.
5. **Entropy.** Đường thẳng cắt trục đứng ở $\Delta_\mathrm{r}S/R$. $\Delta_\mathrm{r}S$ bằng bao nhiêu, và dấu của nó nói gì?
6. **Một dự đoán.** Khớp lại chỉ với chín hàng, đến 40 °C. Viết ra $\mathrm{p}K_\mathrm{a}$ mà đường thẳng này cho ở 50 °C, rồi mới nhìn vào bảng.
7. **Hằng số kia.** Làm bước 2 cho $K_\mathrm{b}$. Có được một đường thẳng không? Lấy độ dốc của bốn điểm đầu và độ dốc của bốn điểm cuối.

:::

## Hai công thức mà bạn cần

Công thức thứ nhất có ở Chương 5. Độ dốc cho nhiệt, và điểm ứng với $1/T$ bằng không cho entropy:

$$ \ln K = -\frac{\Delta_\mathrm{r}H}{R}\,\frac{1}{T} + \frac{\Delta_\mathrm{r}S}{R} $$ {#eq:pro-lab-line}

Nó đúng khi $\Delta_\mathrm{r}H$ và $\Delta_\mathrm{r}S$ không đổi theo nhiệt độ. Có đúng thế không, bảng số có thể cho bạn biết. Công thức thứ hai là sai số chuẩn của một độ dốc, chính là công thức trong bài thực hành trên giấy của Chương 6. Một bảng tính cho cả hai bằng hàm LINEST.

## So sánh

Hãy tự làm phần của bạn trước. Một chương trình nhỏ, `fetch.py` trong thư mục của bộ dữ liệu, khớp cùng đường thẳng ấy. Các con số khác chúng tôi tính bằng một chương trình thứ hai.

- **Nó giảm thế nào.** Giảm 0,351 ở đầu lạnh và 0,266 ở đầu ấm. Đồ thị cong: một đường thẳng theo $\theta$ lệch khỏi các điểm đến 0,039, gấp bốn mươi lần độ không đảm bảo của chúng (@fig:pro-two-axes-two-misses).
- **Nhiệt.** Độ dốc là $-6284 \pm 5$ K, nên $\Delta_\mathrm{r}H = 6284 \times 8{,}3145 = 5{,}225\times10^4$ J/mol. Đó là \qty{52.25}{kJ/mol}, với sai số chuẩn 0,04. Các tác giả có 52,22.
- **Phần còn lại.** Không điểm nào cách đường thẳng quá 0,0020 (@fig:pro-ammonium-van-t-hoff). Nhiều nhất là 2,4 lần độ không đảm bảo đã ghi, nên một đường thẳng là gần đủ tốt, nhưng không hoàn hảo.
- **Entropy.** Đường thẳng cắt trục ở $-0{,}21$, nên $\Delta_\mathrm{r}S = -1{,}8 \pm 0{,}1$ J/(mol K). Như thế gần như bằng không. Một ion dương biến thành một ion dương khác, và trật tự trong nước hầu như không đổi.
- **Dự đoán.** Đường thẳng của chín hàng cho $8{,}535 \pm 0{,}0014$ ở 50 °C. Bảng ghi $8{,}5387 \pm 0{,}0011$. Độ lệch là 0,0035, khoảng gấp đôi mức mà các sai số cho phép. Nó nhỏ, và nó nói rằng enthalpy có đổi chút ít trên đường đi.
- **Hằng số kia.** Không phải đường thẳng. Từ 0 đến 15 °C, độ dốc cho \qty{8.0}{kJ/mol}, còn từ 35 đến 50 °C chỉ cho \qty{1.3}{kJ/mol}. Vì $K_\mathrm{b} = K_\mathrm{w}/K_\mathrm{a}$, nhiệt của nó bằng nhiệt của sự phân li nước trừ đi nhiệt ở bước 3. Số thứ hai giữ nguyên. Số thứ nhất nhỏ dần khi nước ấm lên.

::: figure fig:pro-two-axes-two-misses {fig=p2-08-two-axes-two-misses width=1}
Những gì mà đường thẳng tốt nhất bỏ sót, vẽ cùng một thang. Theo nhiệt độ, các độ lệch xếp thành hình cái bát, còn trên trục tốt hơn thì chúng gần như biến mất.
:::

::: figure fig:pro-ammonium-van-t-hoff {fig=p2-08-ammonium-van-t-hoff width=1}
Mười một nhiệt độ trên một đường thẳng [@bates1949, Table 3]. Bên dưới là phần mà đường thẳng không giải thích được, cùng với độ không đảm bảo mà các tác giả ghi cho từng điểm.
:::

**Độ không đảm bảo nào là trung thực?** Đường thẳng của bạn nói 0,04 kJ/mol. Với cùng bảng số ấy, các tác giả nói enthalpy của họ đúng trong phạm vi 0,3. Vì sao họ tin nó ít hơn? Họ đã thử một công thức thứ hai, trong đó enthalpy thay đổi theo nhiệt độ. Công thức ấy khớp với bảng tốt ngang đường thẳng, và nó cho 52,5 ở 0 °C, 51,8 ở 50 °C. Sai số chuẩn cho bạn biết các điểm giữ chặt một đường thẳng đến đâu. Nó không thể cho bạn biết liệu có nên vẽ một đường thẳng hay không.

Các bảng nhiệt cho cùng con số ấy bằng một con đường khác. Ở đó ion ammonium có \qty{-132.51}{kJ/mol} và ammonia trong nước có \qty{-80.29}{kJ/mol}, nên phản ứng này tốn 52,22 [@wagman1968]. Hai con số khớp nhau rất tốt, nhưng chúng tôi không biết những người lập bảng có dùng cả bài báo này hay không.

## Điều đó thay đổi gì trong một cốc nước

Lấy nước ở pH 8,0 có một chút ammonia. Phần là $\ce{NH3}$ chứ không phải $\ce{NH4+}$ bằng $1/(1 + 10^{\mathrm{p}K_\mathrm{a} - 8{,}0})$. Ở 5 °C đó là 1,2 phần trăm, ở 25 °C là 5,4, và ở 45 °C là 18 (@fig:pro-ammonia-share). Chỉ $\ce{NH3}$ mới rời khỏi nước và đến được mũi bạn, vì một ion thì ở lại với nước. Vậy cùng một cốc nước, khi ấm lên thì nặng mùi hơn, và có hai lí do. Ammonia rời khỏi nước ấm dễ hơn: theo bài báo, lượng của nó ở phía trên mặt nước ở 25 °C nhiều hơn ba lần so với ở 0 °C [@bates1949, page 421]. Và ở đây còn có nhiều ammonia hơn để mà bay ra.

::: figure fig:pro-ammonia-share {fig=p2-08-ammonia-share width=1}
Phần ammonia không mang điện tích trong nước ở pH 8,0. Đường cong được tính từ các hằng số đo năm 1949, và những chấm nhỏ là mười một nhiệt độ của phép đo ấy.
:::

## Thay đổi một điều

- Lần lượt bỏ ra từng hàng. Hàng nào làm $\Delta_\mathrm{r}H$ dịch nhiều nhất, và vì sao đó là một hàng ở đầu bảng hay cuối bảng?
- Dùng 273,16 thay cho 273,15, như các tác giả đã làm. Kết quả có khác đi đến mức phải để ý không?
- Trước khi tính: pH của một dung dịch ammonium chloride thay đổi thế nào từ 0 đến 50 °C? Sau đó hãy lấy \qty{0.10}{mol/L} và công thức gần đúng.
