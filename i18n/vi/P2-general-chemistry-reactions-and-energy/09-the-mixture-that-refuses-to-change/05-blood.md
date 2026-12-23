---
title: Dung dịch đệm biết thở
source: content/P2-general-chemistry-reactions-and-energy/09-the-mixture-that-refuses-to-change/05-blood.md
source_hash: bfaf2624
translator: agent:vi-2026-12
reviewed_by: ""
---

Mỗi ngày, thức ăn để lại trong bạn khoảng 1 mmol acid cho mỗi kilôgam cơ thể, tức là 70 đến 100 mmol ở một người lớn [@tucker2025]. Máu có \qty{24}{mmol/L} hydrogencarbonate. Trong năm lít, vào khoảng lượng máu của một người, như thế là 120 mmol. Hãy tính theo quy tắc của mục thứ ba. Đến ngày thứ hai, base của cặp đã hết và pH gãy (@fig:buf-two-days). Vậy mà điều đó không bao giờ xảy ra. Chỗ sai ở đâu?

::: figure fig:buf-two-days {fig=p2-09-two-days width=1}
Lượng hydrogencarbonate của năm lít máu, tính bằng mmol, nếu máu nằm trong một cái bình kín. Phần vẽ nét đứt là phần mà acid của ngày hôm ấy đã lấy đi.
:::

Chỗ sai là chữ *bình*. Bình thì giữ lại những gì ở trong nó. Máu thì không.

## Một dung dịch đệm có hai cánh cửa {#sec:buf-two-doors}

Cặp ở trong máu là carbon dioxide và hydrogencarbonate. Proton nào đi vào cũng gặp base:

$$ \ce{HCO3- + H3O+ <=> CO2 + 2 H2O} $$ {#eq:buf-blood}

Bạn biết sản phẩm này. Nó là chất khí trong hơi thở của bạn. @fig:buf-blood-open cho thấy cơ thể làm được gì với nó mà không cốc nào làm được.

::: figure fig:buf-blood-open {fig=p2-09-blood-open width=1}
Dung dịch đệm của máu với hai cánh cửa. Phổi cho acid của cặp ra ngoài. Thận đưa base của cặp trở lại.
:::

Cánh cửa thứ nhất là phổi. Phổi làm việc trong vài phút. Mỗi ngày, cơ thể đốt thức ăn và làm ra khoảng \qty{15000}{mmol} $\ce{CO2}$ [@tucker2025], và tất cả đi ra qua cánh cửa này. So với chừng ấy, vài milimol sinh ra khi máu thu nhận một ít acid chẳng là gì.

Cánh cửa thứ hai là thận. Cứ mỗi proton bị bắt thì mất đi một $\ce{HCO3-}$, và không hơi thở nào đưa nó trở lại được. Thận làm ra những ion mới và thải acid đi dưới một dạng khác. Muốn thay đổi nhiều, thận cần vài ngày. Vậy phổi giữ cho $\ce{CO2}$ ổn định, thận giữ cho $\ce{HCO3-}$ ổn định, và tỉ số của hai thứ quyết định pH.

::: pitfall pit:buf-breath
"Chúng ta thở acid ra ngoài." Proton thì không. Nó ở lại trong cơ thể, trong một phân tử nước. Thứ ra đi là $\ce{CO2}$, và cùng với nó, khả năng phản ứng đi ngược trở lại cũng ra đi.
:::

## pH của máu trong một dòng {#sec:buf-blood-ph}

Tỉ số cần nồng độ của $\ce{CO2}$ tan. Các bác sĩ không đo trực tiếp nồng độ ấy. Họ cho biết áp suất của khí $\ce{CO2}$ ở trạng thái cân bằng với máu. Áp suất gấp đôi thì khí trong chất lỏng cũng gấp đôi, và ở nhiệt độ cơ thể, mỗi kilôpascal giữ được \qty{0.230}{mmol/L} khí tan. @fig:buf-pressure-to-gas vẽ đường thẳng này cho ba người mà bạn sẽ gặp trong ví dụ. $\mathrm{p}K_\mathrm{a}$ ở đó là 6,105 [@rocktaeschel2003]. Trong Chương 8 nó là 6,37, cho nước mát và tinh khiết. Máu thì ấm và mặn, và bạn đã gặp cả hai lí do trong @sec:buf-three-conditions.

::: figure fig:buf-pressure-to-gas {fig=p2-09-pressure-to-gas width=0.95}
Từ áp suất $\ce{CO2}$ mà bác sĩ ghi đến nồng độ $\ce{CO2}$ tan mà tỉ số cần, ở nhiệt độ cơ thể.
:::

::: example ex:buf-blood (Phổi làm việc ít đi, và phổi làm việc nhiều hơn)
Một người đang nghỉ có \qty{24}{mmol/L} $\ce{HCO3-}$ và áp suất $\ce{CO2}$ là \qty{5.33}{kPa}, mà các bác sĩ gọi là 40 mmHg.

*Khi nghỉ.* Nồng độ $\ce{CO2}$ tan là $0{,}230 \times 5{,}33 = \qty{1.23}{mmol/L}$. Vậy
$$ \mathrm{pH} = \qty{6.105}{} + \log_{10}\frac{24}{\qty{1.23}{}} = \qty{6.105}{} + \qty{1.290}{} = \qty{7.40}{}. $$

*Một lá phổi bệnh để áp suất tăng lên đến* \qty{8.00}{kPa}. Bây giờ có \qty{1.84}{mmol/L}, và pH là $6{,}105 + \log_{10}(24/1{,}84) = 7{,}22$.

*Trên cao, ở độ cao 8400 m của đỉnh Everest,* không khí loãng, và người leo núi thở nhiều không khí hơn hẳn khi ở nhà. Các bác sĩ đã lấy máu ở đó, và áp suất trung bình của $\ce{CO2}$ chỉ là \qty{1.77}{kPa} [@grocott2009]. Như thế là \qty{0.41}{mmol/L}. Nếu hydrogencarbonate vẫn là 24 thì pH sẽ là $6{,}105 + \log_{10}(24/0{,}41) = 7{,}87$.
:::

Máu khoẻ mạnh ở giữa 7,35 và 7,45 [@tucker2025]. Vậy 7,87 nằm ở ngoài rất xa, thế mà những người leo núi ấy vẫn đi được. Trong phép tính có một chữ "nếu". Một chuyến leo như thế mất nhiều tuần, và trong nhiều tuần thận có thể thải đi rất nhiều hydrogencarbonate. Nó phải giảm đến đâu để có pH 7,40? Tỉ số phải trở lại là 19,5, nên nó là $19{,}5 \times 0{,}41 = \qty{8.0}{mmol/L}$, một phần ba giá trị thường ngày. (Các bác sĩ cũng có đo pH. Chúng tôi chỉ đọc được phần tóm tắt của bài báo, và ở đó không có con số ấy.) @fig:buf-blood-ratios đặt bốn trường hợp cạnh nhau.

::: figure fig:buf-blood-ratios {fig=p2-09-blood-ratios width=1}
Hai chất của cặp trong máu, theo cùng một tỉ lệ. Ở hàng đầu và hàng cuối, các lượng khác nhau rất xa, nhưng tỉ số thì như nhau, và pH cũng vậy. Hàng thứ ba là phép tính có chữ "nếu".
:::

@fig:buf-blood-map đặt tất cả lên một tấm bản đồ. Phổi đưa bạn từ đường cong này sang đường cong khác. Thận đưa bạn đi dọc theo một đường cong.

::: figure fig:buf-blood-map {fig=p2-09-blood-map width=1}
Bản đồ của máu. Trên mỗi đường cong, áp suất của $\ce{CO2}$ không đổi. Dấu chấm màu là một người đang nghỉ. Các dấu chấm đen: sáu vận động viên trong một cuộc đua 2000 m, đo lúc nghỉ, sau 2, 4 và 6 phút, và hai lần trong lúc nghỉ sau cuộc đua [@nielsen2022]. Trong cuộc đua, nước muối được truyền vào tĩnh mạch của họ, vì thử nghiệm so sánh nó với một chất lỏng khác. Các mũi tên là phép tính cho Everest: trước hết là phổi, sau đó là thận.
:::

Bây giờ hãy tìm trên bản đồ những vận động viên đã gặp ở đầu chương. Trong sáu phút, lactate trong máu họ tăng \qty{17.4}{mmol/L}, và hydrogencarbonate giảm \qty{14.0}{mmol/L}. Các proton còn lại đi vào những chất đệm khác, như các protein của máu. Thận thì quá chậm cho một cuộc đua. Nhưng hãy nhìn lại các dấu chấm đen. Chúng không leo lên những áp suất $\ce{CO2}$ cao hơn, dù trong mỗi lít đã sinh ra 14 mmol khí này. Chúng còn đi xuống một chút. Các vận động viên đã thở hết ra ngoài.

## Vì sao cánh cửa mở quý giá đến thế {#sec:buf-open}

Nếu cũng chất lỏng ấy nằm trong một chai kín thì sao? \qty{14.0}{mmol/L} sẽ ở lại dưới dạng $\ce{CO2}$. Base giảm từ 25,2 xuống 11,2, acid của cặp tăng từ 1,2 lên 15,2, và pH là $6{,}105 + \log_{10}(11{,}2/15{,}2) = 5{,}97$. Còn các vận động viên thì có 7,17. @fig:buf-blood-closed-open cho thấy điều tương tự với một người đang nghỉ.

::: figure fig:buf-blood-closed-open {fig=p2-09-blood-closed-open width=1 interactive=blood-two-doors}
Acid mạnh đi vào một chất lỏng có \qty{24}{mmol/L} $\ce{HCO3-}$ và \qty{1.23}{mmol/L} $\ce{CO2}$, tính toán. Đường đứt: một chai có nắp. Đường liền: $\ce{CO2}$ thoát ra cho đến khi nồng độ của nó trở lại như cũ. Protein và các chất đệm khác không được tính.
:::

Theo quy tắc của @sec:buf-capacity-number, đây là một dung dịch đệm tồi. pH của nó cách $\mathrm{p}K_\mathrm{a}$ 1,3 bậc, tít dưới sườn đồi, với hai mươi phần base cho một phần acid. Vì sao nó làm việc tốt thế?

::: derivation der:buf-open (Dung lượng của một dung dịch đệm mở)
Gọi $s$ là nồng độ của $\ce{CO2}$ tan. Phổi giữ cho nó cố định.

1. *Hằng số acid* cho $[\ce{HCO3-}] = K_\mathrm{a}s/h$. Ở vế phải chỉ có $h$ thay đổi được.
2. *Các điện tích.* Nếu base mạnh đi vào, các ion sodium của nó cần ion mang điện trái dấu, và ở gần pH 7,4 đó là $\ce{HCO3-}$. Số ion $\ce{OH-}$ và $\ce{H3O+}$ chưa bằng một phần mười nghìn của chúng, nên ta bỏ qua. Các ion khác vẫn như cũ. Vậy $c_\mathrm{b} = K_\mathrm{a}s/h$ cộng với một hằng số.
3. *Lấy đạo hàm,* với $\mathrm{d}h/\mathrm{d}\,\mathrm{pH} = -h\ln 10$ như trước:
$$ \beta = -\frac{K_\mathrm{a}s}{h^2}\times(-h\ln 10) = \ln 10\,\frac{K_\mathrm{a}s}{h} = \ln 10\,[\ce{HCO3-}]. $$ {#eq:buf-open}
4. *So sánh với chai kín.* Ở đó @eq:buf-capacity cho $\ln 10\,[\ce{HCO3-}]\,s/([\ce{HCO3-}] + s)$. Vậy dung dịch đệm mở tốt hơn theo hệ số $([\ce{HCO3-}] + s)/s$.
:::

::: lean der:buf-open
**Máy tính đã kiểm tra điều này.** Lean đã kiểm tra độ dốc của bước 3 ở mọi pH, và hệ số $([\ce{HCO3-}] + s)/s$ của bước 4. Nó nhận sẵn hai điều: phổi giữ cho $s$ cố định, và $\ce{OH-}$ cùng $\ce{H3O+}$ không cần tính đến. Cơ thể giữ được $s$ tốt đến đâu là câu hỏi cho các bác sĩ, không phải cho Lean.
:::

Với các con số của chúng ta, dung dịch đệm mở có $\beta = 2{,}303 \times 24 = \qty{55}{mmol/L}$, còn dung dịch đệm kín có \qty{2.7}{mmol/L}. Hệ số là $25{,}23/1{,}23 = 20{,}5$. Không còn ngọn đồi nào nữa. Chỗ yếu của dung dịch đệm kín là acid của cặp quá hiếm, nên mỗi lượng acid nhỏ đi vào lại làm nó tăng lên theo một hệ số lớn. Cánh cửa mở xoá đi chỗ yếu ấy (@fig:buf-lid-and-door), và điều quyết định bây giờ là kho dự trữ base.

::: figure fig:buf-lid-and-door {fig=p2-09-lid-and-door width=1}
Hai chất của cặp trước và sau khi thêm \qty{10}{mmol/L} acid mạnh, tính bằng mmol/L, tính toán. Trong cả hai trường hợp, base giảm một lượng như nhau. Qua cánh cửa mở, $\ce{CO2}$ mới sinh ra đi mất.
:::

Hãy thử lại điều này trên hình. Mười milimol acid sẽ làm pH giảm khoảng $10/55 = 0{,}18$. Đường cong giảm 0,23, nhiều hơn một chút, vì trên đường đi kho dự trữ vơi dần.

::: simulation sim:buf-blood (Cùng một lượng acid, dưới nắp và ngoài trời) {sim=blood}
Chương trình tính hai đường cong. Bạn cho nó lượng hydrogencarbonate tính bằng mmol/L, áp suất $\ce{CO2}$ tính bằng kPa và lượng acid mạnh tính bằng mmol/L, và nó cho pH cùng dung lượng của cả hai chất lỏng, trước và sau. Nếu bạn không đổi gì, nó lấy người đang nghỉ và \qty{10}{mmol/L} acid.

- Cho nó lấy kho dự trữ của một người leo núi, bằng `-base 8 -pressure 1.77`. pH lúc đầu lại là 7,40. Đoán trước: bây giờ cùng lượng acid ấy đưa máu mở đi xa đến đâu, và vì sao cánh cửa không giúp được?
- Cho nó các con số của những vận động viên, `-base 25.2 -acid 14.0`. Máu mở của chương trình dừng ở chỗ thấp hơn con số 7,17 của họ, vì nó giữ áp suất đúng y như cũ. Các vận động viên hẳn đã làm gì với áp suất? Hãy tìm áp suất cho 7,17.
- Những thứ mà chương trình bỏ qua thì lớn trong một cơ thể thật: protein, hồng cầu và thận. Thứ nào trong đó sẽ làm đường cong phẳng hơn chỉ trong vòng một phút?
:::

::: check chk:blood
1. Áp suất $\ce{CO2}$ trong máu của một người tăng gấp đôi, còn hydrogencarbonate vẫn như cũ. pH giảm bao nhiêu? Bạn không cần hằng số nào.
2. Vì bệnh, hydrogencarbonate của một người giảm còn \qty{12}{mmol/L}. Áp suất $\ce{CO2}$ nào sẽ giữ pH ở 7,40? Bạn đoán người ấy thở thế nào?
3. Một ống máu để đo pH được đậy kín ngay và không có không khí ở trên mặt chất lỏng. Trong một cốc để hở thì pH sẽ đi về phía nào, và vì sao?
4. Vì sao phổi không thể giữ cho một người khoẻ mạnh suốt một tháng nếu thận ngừng làm việc?
:::

Nói cho đúng thì dung dịch đệm không hề từ chối thay đổi. Nó chỉ thay đổi ít, chừng nào hai chất của nó còn đủ. Trong một cái cốc, đó là chuyện của vài giọt; còn trong bạn, nó kéo dài chừng nào bạn còn thở và thận còn làm việc.
