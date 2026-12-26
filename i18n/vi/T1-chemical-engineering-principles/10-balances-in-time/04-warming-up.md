---
title: Nóng dần lên
source: content/T1-chemical-engineering-principles/10-balances-in-time/04-warming-up.md
source_hash: 1270e8da
translator: agent:vi-2026-12
reviewed_by: ""
---

Vì sao cứ đứng canh thì nồi mãi không sôi? Có một câu trả lời: vì bạn sốt ruột. Câu trả lời kia thú vị hơn: có những cái nồi *không bao giờ* sôi, dù bạn chờ bao lâu. Và bạn có thể nói trước đó là những nồi nào.

## Nhiệt cũng có phép cân bằng {#sec:tim-energy-account}

Trong @sec:enf-steady-account, một dòng năng lượng đi vào một cái hộp, và đúng dòng ấy lại đi ra. Với ấm đun thì không như vậy. Năng lượng đi vào, rất ít đi ra, và phần chênh lệch ở lại bên trong. Ta thấy nó dưới dạng nhiệt độ.

::: theorem thm:tim-energy (Một nhiệt độ thay đổi) {lean="none: phép cân bằng năng lượng cho một khoảng thời gian ngắn; bài đưa ra lập luận, và nó dựa vào tự nhiên"}
Một cái hộp chứa khối lượng $m$ của một chất lỏng có nhiệt dung riêng $c_p$. Nó được khuấy đều và ở đâu cũng có nhiệt độ $T$. Không có gì chảy vào hay chảy ra, không có gì phản ứng, và không có gì sôi. Áp suất không đổi. Khi đó
$$ m\,c_p\,\frac{\mathrm{d}T}{\mathrm{d}t} = \dot Q_\mathrm{in} - \dot Q_\mathrm{out} . $$ {#eq:tim-energy}
:::

*Vì sao?* Ở áp suất không đổi, nhiệt mà một vật nhận vào là độ biến thiên enthalpy của nó, và với một chất lỏng chỉ ấm lên thì đó là $m\,c_p\,\Delta T$. Lấy điều này cho một khoảng thời gian ngắn, chia cho thời gian, thế là xong. Công của máy khuấy bị bỏ qua. Với cái thìa trong nồi thì bỏ qua là đúng. Với một cỗ máy lớn nhào bột thì không.

Hãy so với @eq:tim-content. Bây giờ lượng chứa là nhiệt, và mực nước là nhiệt độ. $m\,c_p$ cho biết cái chậu "rộng" đến đâu: cần bao nhiêu nhiệt để lên một độ.

::: example ex:tim-kettle (Ấm đun mất bao lâu?)
Trong ấm có 1,5 kg nước ở 15 °C. Dưới đế ấm ghi 2200 W. *Khi nào nước sôi?*

*Trước hết, không dùng giải tích.* Nước cần $1{,}5 \times 4{,}19 \times 85 = 534$ kJ. Mỗi giây đem đến 2,2 kJ. Vậy mất $534/2{,}2 = 243$ s, tức là 4 phút.

*Rồi đến độ dốc:*
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = \frac{\qty{2.2}{kJ/s}}{\qty{1.5}{kg}\times\qty{4.19}{kJ/(kg.K)}} = \qty{0.35}{K/s} . $$
Cứ 3 giây lên một độ, lúc nào cũng vậy. Đường cong là một đường thẳng (@fig:tim-kettle-in-time).

*Thử kiểm tra ở nhà thì sao?* Ấm thật cần lâu hơn phép tính một chút. Bản thân cái ấm cũng nóng lên, và một ít hơi nước bay đi trước khi nước sôi. Nếu ấm của bạn *nhanh hơn* phép tính thì phép tính sai, hoặc trong ấm có ít nước hơn.
:::

::: figure fig:tim-kettle-in-time {fig=t1-10-kettle-in-time width=1}
Phía trên là ấm đun trên đường thẳng của nó. Phía dưới là cái nồi trên bếp yếu, một lần để mở và một lần đậy vung. Đường nét đứt là nhiệt độ sôi của nước.
:::

## Cái nồi không bao giờ sôi {#sec:tim-pot}

Bây giờ đến một cái bếp yếu. Trong nồi cũng có 1,5 kg nước, và bếp cho nồi 300 W. Trong bếp là 20 °C. Nồi không đậy vung thì mất nhiệt ra căn bếp, và càng nóng thì mất càng nhiều. Ta nói rằng cứ ấm hơn phòng một độ thì nó mất 6 W. Đây là một số tròn của chúng tôi.

Nó đứng yên ở đâu? Bây giờ bạn đã biết cách làm. Khi đứng yên, ra bằng vào:
$$ \qty{6}{W/K} \times (T_\infty - \qty{20}{\degree C}) = \qty{300}{W}, \qquad T_\infty = \qty{70}{\degree C} . $$

*Bảy mươi độ.* Cái nồi không bao giờ sôi. Bếp đang bật, giây nào nước cũng nhận nhiệt, thế mà nhiệt kế vẫn dừng. Tất cả những gì đi vào lại đi ra căn bếp.

Nó đến đó nhanh thế nào? Mỗi giây nồi mất một *phần* cố định của độ chênh so với căn bếp. Vậy đây lại là đường cong cũ, với thời gian lưu trung bình
$$ \tau = \frac{\qty{1.5}{kg}\times\qty{4190}{J/(kg.K)}}{\qty{6}{W/K}} = \qty{1050}{s} = \qty{17.5}{min} . $$
Sau 17,5 phút nó ở 52 °C, sau 35 phút ở 63 °C, và sau một giờ ở 68 °C.

Bây giờ hãy đậy vung lên cái nồi này *trong phép tính*, và cho nó chỉ mất 3 W với mỗi độ. Chỗ dừng dời lên $20 + 300/3 = 120$ °C. Nước không bao giờ đến được 120 °C. Nhưng đường cong *nhắm* tới đó, và trên đường đi nó qua 100 °C, sau 56 phút. Khi ấy nước sôi. Cái vung không đem đến chút nhiệt nào. Nó chỉ dời chỗ dừng.

::: remark rem:tim-real-pot (Cái nồi này thật đến đâu?)
Không hoàn toàn thật. Một cái nồi mở thật sự mất nhiệt chủ yếu vì nước bay hơi, và gần 100 °C nước bay hơi nhiều hơn hẳn so với ở 50 °C (Chương 6). Vì vậy con số 6 W/K không cố định. Gần 100 °C, phần mất tăng nhanh hơn đường thẳng của ta. *Câu hỏi* thì vẫn thế: vẽ nhiệt đi vào, vẽ nhiệt đi ra theo nhiệt độ, rồi tìm giao điểm.
:::

## Một ngôi nhà trong đêm đông {#sec:tim-house}

Bên nhiều bàn ăn ở xứ lạnh, người ta cãi nhau về chuyện này. Ban đêm tắt sưởi có lợi gì không? "Không," một người nói, "sáng ra ngôi nhà lại cần từng ấy nhiệt để ấm trở lại." Ai đúng?

::: example ex:tim-house (Tắt sưởi ban đêm)
Hãy lấy một ngôi nhà mất 0,2 kW với mỗi độ. Ngoài trời là 0 °C. Khi tắt sưởi, độ chênh của nó so với ngoài trời giảm dần với thời gian lưu trung bình 50 h. Đây là các số tròn của chúng tôi.

*Nếu cứ sưởi suốt:* để giữ 20 °C, ngôi nhà lúc nào cũng cần $0{,}2 \times 20 = 4$ kW.

*Nếu tắt 8 giờ:* nhiệt độ giảm xuống $20 \times \mathrm{e}^{-8/50} = 17{,}0$ °C. Trong tám giờ nó chỉ mất 3 độ.

*Buổi sáng,* máy sưởi cho 8 kW, hết sức của nó. Khi đứng yên, trong nhà sẽ là 40 °C. Vậy ngôi nhà đang đi từ 17 lên 40 °C, và nó qua 20 °C sau
$$ \qty{50}{h} \times \ln\frac{40-\qty{17.0}{}}{40-20} = \qty{6.9}{h} . $$

*Tiền điện:* $6{,}9 \times 8 = 55$ kWh. Nếu sưởi suốt thì trong cùng thời gian ấy là $14{,}9 \times 4 = 60$ kWh.

Vậy có tiết kiệm được, khoảng 7 phần trăm. *Vì sao?* Ngôi nhà mát hơn thì mất ít nhiệt hơn. Phần nhiệt nó "lại cần" chỉ là phần nhiệt nó không nhận lúc ban đêm. Cái tiết kiệm được là phần mất ít đi qua tường. Bù lại, buổi sáng trong nhà lạnh khá lâu, vì ngôi nhà này có thời gian lưu trung bình dài.
:::

::: figure fig:tim-house-in-a-night {fig=t1-10-house-in-a-night width=1}
Ngôi nhà trong ví dụ. Diện tích giữa đường thẳng và đường cong là phần tiết kiệm được: độ nhân giờ.
:::

Cả hai người bên bàn đều đã thấy một điều đúng. Một người nhìn vào tường, người kia nhìn vào đồng hồ. Một hình vẽ đặt cả hai lên cùng một trang.

## Nhà máy thức dậy {#sec:tim-start-up}

Một nhà máy chạy suốt năm theo cùng một kiểu là một cái hộp ở trạng thái dừng. Nhưng có lúc nào đó nó phải bắt đầu. Ngày hôm ấy không có gì đứng yên. Các bể đầy lên, các ống nóng lên, sản phẩm đầu tiên chưa đủ tốt. Khởi động mất bao lâu?

Chương 5 có nhiều hộp nối nhau, và lượng chứa của hộp đầu phải đúng trước rồi hộp thứ hai mới đúng được. Hãy lấy trường hợp đơn giản nhất: ba bể khuấy đều nối nhau, mỗi bể có thời gian lưu trung bình 20 min. Lúc 0 phút, hỗn hợp tốt bắt đầu chảy vào bể đầu tiên. Khi nào ở cuối dãy có 95 phần trăm của nó?

| Sau bể | Thời gian lưu trung bình cộng đến đây, min | 95 phần trăm sau, min |
| --------------- | ---: | ---: |
| 1 | 20 | 60 |
| 2 | 40 | 95 |
| 3 | 60 | 126 |

::: figure fig:tim-start-of-a-plant {fig=t1-10-start-of-a-plant width=1}
Cái đi ra sau bể thứ nhất, thứ hai và thứ ba. Đường cong xám là của một bể duy nhất có cùng tổng thể tích.
:::

Trong @fig:tim-start-of-a-plant thấy được hai điều. Trong mười phút đầu, bể cuối hầu như không làm gì, dù mọi thứ đều ổn. Nếu bạn vặn van mà không thấy tác dụng gì, lí do có thể rất đơn giản: tác dụng còn đang trên đường đi. Người nào lúc ấy vặn van thêm lần nữa là đã làm hai lần. Tập T8 xây dựng các bộ điều khiển, và chúng cũng có thể mắc đúng lỗi này.

Và ba bể nhỏ sẵn sàng sau 126 min, còn một bể lớn cùng thể tích thì mãi sau 180. Bạn đã thấy điều này với mấy cái xô: từng bước thì rửa sạch hơn một hộp khuấy đều.

Khởi động cũng là lúc nguy hiểm. Bản báo cáo về Texas City trích một tài liệu hướng dẫn cho nhà máy: trong lúc khởi động, những sự cố như thế xảy ra thường xuyên gấp năm lần so với lúc chạy bình thường [@csbtexascity2007]. Cái tháp ở @sec:tim-texas-city khi ấy đang được khởi động. Phép cân bằng theo thời gian cho bạn thấy một lí do. Ở trạng thái dừng, một ý nghĩ sai về các dòng sớm bị lộ ra, vì các con số không khớp. Lúc khởi động thì *đằng nào* chúng cũng không khớp, và ai cũng nghĩ là phải thế.

## Nhiệt vào, và không có đường ra {#sec:tim-closed}

Trường hợp cuối cùng không có giao điểm. Trong @sec:enf-houston có một bộ trao đổi nhiệt ở Houston, năm 2008. Một phía của nó bị các van khoá lại, và trong đó có chất lỏng. Ở phía kia, hơi nước vẫn tiếp tục đun. Ở trạng thái dừng, chất lỏng mang đi bao nhiêu nhiệt đi vào. Bây giờ không có gì mang nhiệt đi nữa.

::: figure fig:tim-closed-exchanger {fig=t1-10-closed-exchanger width=1}
Bên trái là bộ trao đổi nhiệt với hai dòng: vào bằng ra. Bên phải, phía lạnh bị khoá. Phép cân bằng nhiệt có một mũi tên vào, không có mũi tên ra, và không có chỗ dừng.
:::

Hãy nhìn phép cân bằng trong @fig:tim-closed-exchanger. $\dot Q_\mathrm{in}$ còn đó, $\dot Q_\mathrm{out}$ đã mất. Vậy nhiệt độ có độ dốc mà không có chỗ đứng yên. Nhiệt độ tăng thì áp suất cũng tăng, vì chất lỏng muốn nở ra mà không có chỗ. Ở đây, chỉ có *thời gian* đứng giữa "chưa có gì xảy ra" và "đã quá muộn". Vì thế mọi phần kín của nhà máy có thể bị đun nóng đều cần một lối thoát *tự nó* mở ra. Lối thoát ấy không được chờ một người nhớ đến nó.

Đó cũng là lí do của một quy tắc trong mọi căn bếp: không bao giờ đun một vật chứa đóng kín.

::: figure fig:tim-check-warming {fig=t1-10-check-warming width=1}
Câu hỏi tự kiểm tra. Ba cái nồi trên ba bếp cùng loại. Nồi thứ nhất để mở. Nồi thứ hai đậy vung. Nồi thứ ba để mở và chỉ có một nửa lượng nước. Đường cong nào là của nồi nào?
:::

::: check chk:tim-warming
1. Trả lời câu hỏi của @fig:tim-check-warming.
2. Một ấm 2,2 kW chỉ có 0,5 kg nước ở 15 °C. Mất bao lâu?
3. Cái nồi trên bếp 300 W được đem sang một căn bếp lạnh hơn, 10 °C. Bây giờ nó dừng ở đâu, khi không đậy vung?
4. Trong nhà là 20 °C, và ngoài trời lạnh thêm 10 độ. Ngôi nhà cần thêm bao nhiêu công suất để vẫn giữ 20 °C?
:::
