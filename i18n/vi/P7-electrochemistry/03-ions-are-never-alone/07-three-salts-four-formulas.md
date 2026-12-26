---
title: Ba muối và bốn công thức
source: content/P7-electrochemistry/03-ions-are-never-alone/07-three-salts-four-formulas.md
source_hash: 9d2dca17
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần bảng dưới đây, và một bảng tính hoặc một máy tính bỏ túi có phím $\mathrm{e}^x$. Các con số lấy từ bộ số liệu của Tập A1. Chúng được đọc từ những trang sách ở dạng ảnh. Chưa có người nào so chúng với các trang ấy.

## Câu hỏi

Một công thức mà không ghi nó dừng ở đâu thì mới là nửa công thức. Bạn sẽ tìm chỗ dừng của bốn công thức, cho ba muối. Rồi bạn cho mỗi muối một cỡ riêng, và bạn hỏi cỡ ấy có nghĩa gì.

::: lab lab:com-three-salts (Bốn công thức dừng ở đâu?) {kind=data data=A1/hamer-wu-nacl materials=none}

Các hệ số hoạt độ trung bình là ở 25 °C [@hamer1972].

| $m$, mol/kg | $\ce{HCl}$ | $\ce{NaCl}$ | $\ce{KNO3}$ |
| --- | --- | --- | --- |
| 0,001 | 0,965 | 0,965 | 0,964 |
| 0,005 | 0,929 | 0,928 | 0,924 |
| 0,01 | 0,905 | 0,903 | 0,896 |
| 0,02 | 0,876 | 0,872 | 0,860 |
| 0,05 | 0,832 | 0,822 | 0,797 |
| 0,1 | 0,797 | 0,779 | 0,735 |
| 0,2 | 0,768 | 0,734 | 0,662 |
| 0,5 | 0,759 | 0,681 | 0,546 |

**Việc của bạn.**

1. Tính $\lambda_\mathrm{D} = \qty{0.3045}{nm}/\sqrt{m}$ cho mỗi hàng.
2. Tính $\gamma$ theo định luật giới hạn, $\ln\gamma = -\qty{0.715}{nm}/(2\lambda_\mathrm{D})$. Trừ đi giá trị trong bảng, và viết chỗ sai bằng phần trăm của giá trị ấy. Làm cho cả ba muối.
3. Làm lại với $\lambda_\mathrm{D} + \qty{0.50}{nm}$ thay cho $\lambda_\mathrm{D}$.
4. Làm lại với quy tắc Davies, $\lg\gamma = -0{,}509\,\bigl(\sqrt{m}/(1+\sqrt{m}) - 0{,}30\,m\bigr)$.
5. Với mỗi công thức và mỗi muối, tìm hai hàng mà giữa chúng chỗ sai vượt 1 phần trăm.
6. Lật ngược định luật có cỡ, $a = \qty{0.715}{nm}/(-2\ln\gamma) - \lambda_\mathrm{D}$. Tính $a$ cho mỗi hàng từ 0,01 trở đi. Nó có giữ nguyên không?
7. Chọn cho mỗi muối một $a$, sao cho chỗ sai đến 0,1 mol/kg nhỏ nhất có thể. Công thức này đưa bạn đi được bao xa?

:::

Hãy tự làm trước. Phần còn lại của trang là kết quả của chúng tôi.

## So sánh

Chỗ sai tính bằng phần trăm:

| $m$ | $\ce{HCl}$: giới hạn; 0,50 nm; Davies | $\ce{NaCl}$: giới hạn; 0,50 nm; Davies | $\ce{KNO3}$: giới hạn; 0,50 nm; Davies |
| --- | --- | --- | --- |
| 0,001 | −0,1; 0,0; 0,0 | −0,1; 0,0; 0,0 | 0,0; 0,1; 0,1 |
| 0,005 | −0,9; −0,1; −0,2 | −0,8; 0,0; −0,1 | −0,4; 0,5; 0,3 |
| 0,01 | −1,7; −0,1; −0,3 | −1,5; 0,1; −0,1 | −0,8; 0,9; 0,7 |
| 0,05 | −7,6; −0,8; −1,3 | −6,4; 0,4; −0,1 | −3,5; 3,6; 3,1 |
| 0,1 | −13,4; −1,7; −1,9 | −11,4; 0,5; 0,3 | −6,1; 6,6; 6,3 |
| 0,5 | −42,6; −10,3; −3,3 | −36,0; 0,0; 7,7 | −20,1; 24,7; 34,4 |

::: figure fig:com-data-three-salts {fig=p7-03-data-three-salts width=1}
Ba muối của bảng cùng với định luật giới hạn. Tất cả đều bắt đầu trên đường thẳng. Hydrochloric acid rời đường trước tiên, còn potassium nitrate ở gần nó lâu nhất. Số liệu từ [@hamer1972].
:::

::: figure fig:com-data-residuals {fig=p7-03-data-residuals width=1}
Chỗ sai của định luật khi mỗi muối có cỡ riêng. Dải xám là 1 phần trăm. Các cỡ là 0,60 nm cho hydrochloric acid, 0,47 cho muối ăn và 0,20 cho potassium nitrate. Tính từ [@hamer1972].
:::

**Định luật giới hạn sai về phía dưới.** Mọi chỗ sai của nó đều có dấu trừ. Nó lấy đi quá nhiều của muối nào cũng thế, vì các điểm của nó cho làn sương vào đến tận tâm ion.

**Muối tốt nhất, vì một lí do sai.** Định luật giới hạn đúng lâu nhất với potassium nitrate. Đừng nói rằng potassium nitrate là muối lí tưởng nhất trong ba muối. Nó *kém* lí tưởng nhất: $\gamma$ của nó nhỏ nhất. Hai cái sai trái dấu che cho nhau. Định luật quên cỡ của ion, và nó cũng quên rằng các ion này thích ở cạnh nhau.

**Một số 0 chẳng nói gì.** Ở hàng 0,5, cỡ 0,50 nm đúng với muối ăn đến 0,0 phần trăm. Ở 0,05 nó đã lệch 0,4. Một đường cong cắt một đường cong khác thì đúng tại chỗ cắt. Nó không đúng nhờ chỗ cắt ấy.

**Ba cỡ.** Đến 0,1 mol/kg, chúng tôi khớp tốt nhất với 0,60, 0,47 và 0,20 nm. Khi ấy các chỗ dừng ở mức 1 phần trăm là 0,15, 0,39 và 0,22 mol/kg. Nếu bạn được 0,58 hay 0,62 cho acid thì bạn đã coi trọng những hàng khác hơn. Cỡ của acid không cố định (bước 6), nên giá trị tốt nhất tuỳ vào các hàng. Cỡ của potassium nitrate nhỏ hơn mọi khoảng cách có thể có giữa các ion (@sec:com-size-moves).

**Chữ số cuối.** Ở 0,001 mol/kg, nửa đơn vị ở chữ số cuối của $\gamma$ làm $a$ dịch đi 0,15 nm. Ở 0,1 mol/kg nó làm $a$ dịch 0,004 nm. Vì thế bước 6 bắt đầu từ 0,01. Nơi định luật đúng nhất cũng là nơi bảng nói ít nhất về cỡ.

## Thay đổi một điều

- Lấy chỗ dừng ở mức 5 phần trăm thay cho 1. Công thức nào được lợi nhất?
- Khớp cùng lúc $a$ và độ dốc của một đường thẳng thêm vào $b\,m$ trong $\lg\gamma$, cho hydrochloric acid đến 0,5 mol/kg. Trả giá thêm một con số, bạn đi xa thêm được bao nhiêu?
- Bộ số liệu của Tập A1 có 30 hàng cho muối ăn, đến tận dung dịch bão hoà. Ở nồng độ molan nào thì định luật giới hạn sai hai lần?
