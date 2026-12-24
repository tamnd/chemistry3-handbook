---
title: Những con số do chúng ta ấn định
source: content/F3-measurement-and-statistics-for-chemists/13-the-constants/05-numbers-that-we-fixed.md
source_hash: 2065256e
translator: agent:vi-2026-12
reviewed_by: ""
---

Sau một câu chuyện như thế, có lẽ bạn nghĩ người ta đã chán các hằng số, hoặc sẽ đo thêm một trăm năm nữa. Họ làm ngược lại. Tháng 11 năm 2018, một hội nghị lấy con số tốt nhất đang có và tuyên bố nó là chính xác. Từ ngày 20 tháng 5 năm 2019, một mol có 6,02214076 × 10²³ nguyên tử, và không ai có thể tìm ra con số nào khác [@sibrochure2019, Appendix 1].

Có thể bỏ phiếu về thiên nhiên được không? Và mọi điều chưa chắc đã đi đâu, từ lớp vỏ của quả cầu đến những cái cân không đồng ý với nhau?

## Trước khi được ấn định {#sec:con-before-it-was-fixed}

@fig:con-constants-by-year cho thấy hằng số Avogadro trong các bảng của CODATA qua từng thời kì. Hãy nhìn nó như bạn đã nhìn các khoảng cách đến Mặt Trời.

::: figure fig:con-constants-by-year {fig=f3-13-constants-by-year width=1}
Hằng số Avogadro trong năm bảng, và giá trị năm 2017 làm chỗ dựa cho cuộc bỏ phiếu. Mỗi thanh kéo dài một độ không đảm bảo đo chuẩn về mỗi phía. Số liệu: [@codataarchive2026], [@codataolder2026], [@bartl2017].
:::

Có hai điều đáng chú ý. Thứ nhất, cả năm bảng đều nằm phía trên đường thẳng. Đây không phải là năm kết quả độc lập cùng trượt do tình cờ. Mỗi bảng lấy lại nhiều thứ từ bảng trước nó, nên chúng có chung sai số, giống như hai quả cầu.

Thứ hai là thanh dài của năm 2002. Sau bốn năm làm việc thêm, độ không đảm bảo *lớn gấp đôi* so với năm 1998. Đó không phải là một bước lùi. Khi ấy các quả cầu bằng silicon thường và các cái cân đã cách nhau xa, và nhóm nói ra điều đó bằng một thanh dài hơn. Năm 2006 thanh lại ngắn, và giá trị cao hơn thật 3,4 lần độ không đảm bảo của nó. Vậy thanh trung thực nhất trong năm thanh là thanh dài nhất.

Khi nào thì được dừng? Không phải khi ai cũng mệt, và không phải khi các con số trông đẹp. Hai điều phải cùng có mặt. Các con đường phải hợp nhau, và phần chưa chắc còn lại phải nhỏ đến mức không ai nhận ra khi dùng. Năm 2017 nó là 10 phần tỉ.

## Một cuộc bỏ phiếu làm được gì {#sec:con-what-a-vote-can-do}

Một cuộc bỏ phiếu không thể bảo tinh thể phải có bao nhiêu nguyên tử. Nhưng nó có thể quyết định chữ "mol" nghĩa là gì. Người ta chỉ bỏ phiếu về điều đó. Lời của @law:usi-si nói như vậy: mol là lượng có *đúng* số hạt này.

Giả sử năm sau có người làm được một quả cầu tốt hơn, và với @eq:con-ball con số ra lớn hơn 50 phần tỉ. Trước năm 2019, câu trả lời sẽ là: vậy $N_\mathrm{A}$ lớn hơn chúng ta tưởng. Ngày nay, câu trả lời là: vậy kilôgam, khối lượng mol hoặc ô mạng của bạn sai. Con số ở yên đó, và một thứ khác phải nhường.

Điều này cũng lật ngược vai trò của quả cầu. Hãy giải @eq:con-ball để tìm khối lượng:
$$ m = \frac{8\,V\,M}{N_\mathrm{A}\,a_\mathrm{Si}^3}. $$ {#eq:con-ball-backwards}
Bây giờ mọi thứ ở vế phải đều là một độ dài, một khối lượng mol hoặc một con số chính xác. Ai đo được quả cầu thì biết khối lượng của nó, không cần đến khối trụ nào ở gần Paris. Ngày trước, kilôgam cho ta số nguyên tử. Bây giờ, số nguyên tử cho ta kilôgam.

::: figure fig:con-before-and-after-2019 {fig=f3-13-before-and-after-2019 width=1}
Cái gì là chính xác và cái gì phải đo, trước ngày 20 tháng 5 năm 2019 và từ đó đến nay. Sáu đại lượng trở thành chính xác, và bốn đại lượng không còn chính xác nữa.
:::

Có hai hằng số trong @fig:con-before-and-after-2019 chưa bao giờ được đưa ra bỏ phiếu, vậy mà chúng vẫn trở thành chính xác.

::: derivation der:con-exact (Hai hằng số tự nhiên thành chính xác) {lean="none: tích của những con số chính xác theo định nghĩa"}
Hằng số Boltzmann $k_\mathrm{B}$ dành cho một hạt, còn hằng số khí $R$ dành cho một mol hạt:
$$ R = N_\mathrm{A}\,k_\mathrm{B} = \qty{6.02214076e23}{} \times \qty{1.380649e-23}{} = \qty{8.31446261815324}{} $$
tính bằng J/(mol K). Cũng theo cách ấy, hằng số Faraday $F$ là điện tích của một mol điện tích nguyên tố:
$$ F = N_\mathrm{A}\,e. $$
Cả hai thừa số đều không có độ không đảm bảo, nên tích cũng không có.
:::

Bảng viết $R$ = \const{R}. Ba dấu chấm ở cuối nói rằng một số chữ số đã được bỏ đi cho gọn. Ở một hằng số đo được, dấu ngoặc ở cuối nói một điều khác: không ai biết các chữ số tiếp theo.

## Phần chưa chắc đã đi đâu {#sec:con-where-the-doubt-went}

Không dụng cụ nào của ai tốt lên trong đêm 20 tháng 5 năm 2019. Vậy phần chưa chắc không thể đã biến mất. @fig:con-where-the-doubt-went cho thấy bây giờ nó ở đâu.

::: figure fig:con-where-the-doubt-went {fig=f3-13-where-the-doubt-went width=1}
Các độ không đảm bảo tương đối. Vòng tròn rỗng là những hằng số đã trở thành chính xác. Chấm đặc là những thứ trước kia chính xác và từ đó phải đo. Mỗi bước trên thang đo gấp mười lần bước trước. Số liệu: [@sibrochure2019, Appendix 1], [@bartl2017], [@codataolder2026].
:::

Hai cặp đầu tiên đúng như bạn chờ đợi. Trước đây, người ta đo hằng số Boltzmann với một bình nước ở điểm ba của nó. Bây giờ hằng số là chính xác, còn điểm ba có đúng độ không đảm bảo mà hằng số từng có. Hằng số Planck và khối trụ cũng đổi chỗ cho nhau như thế (@fig:usi-kilogram-then-and-now).

Nhưng hãy nhìn cặp thứ ba. Hằng số Avogadro từng chưa chắc đến 10 phần tỉ, còn khối lượng mol của carbon-12 chỉ nhận lại 0,45. Phần còn lại đã mất. Sao lại có thể như vậy? Câu trả lời nằm ở @sec:many-roads-one-number. Tích $N_\mathrm{A}h$ từ lâu đã được biết rõ hơn nhiều so với từng thừa số. Giữa hai hằng số chỉ có *một* điều chưa chắc lớn, và đó là điều chưa chắc của kilôgam. Khi cả hai được ấn định, nó đi về khối trụ, đúng nơi của nó. Phần để lại cho carbon-12 là điều chưa chắc nhỏ của tích. Trong @fig:con-one-doubt-in-two-constants, bạn thấy điều chưa chắc duy nhất ấy là một đám dài, còn điều chưa chắc nhỏ là bề rộng của đám.

::: figure fig:con-one-doubt-in-two-constants {fig=f3-13-one-doubt-in-two-constants width=0.8}
Những gì người ta biết về hai hằng số trước năm 2019. Hai trục cho biết khoảng cách đến các con số đã được ấn định, tính bằng phần tỉ. Các chấm được rút thăm từ hai độ không đảm bảo, và khoảng hai trong ba chấm nằm trong mũi tên. Nếu hằng số này quá lớn, thì hằng số kia quá nhỏ một lượng gần bằng thế.
:::

Cặp thứ tư cũng cùng loại. Hằng số từ có mặt trong công thức cho lực giữa hai dây dẫn có dòng điện. Nó chính xác cho đến năm 2019, còn bây giờ nó được đo. Độ không đảm bảo của nó nhỏ hơn hơn 20 lần so với độ không đảm bảo mà điện tích của electron từng có. @exr:con-epsilon có người anh em sinh đôi của nó, hằng số điện.

::: example ex:con-where-it-went (Một mol carbon-12 có còn là 12 gam không?)
Cho đến năm 2019, hằng số khối lượng mol $M_\mathrm{u}$ đúng bằng 1 g/mol, và carbon-12 có đúng 12 g/mol. Bây giờ nó cách số đó bao xa, và giá trị mới nhất hợp với giá trị trước đó đến đâu?

*Bây giờ.* Khối lượng của một nguyên tử carbon-12 là 12 $m_\mathrm{u}$, và một mol có $N_\mathrm{A}$ nguyên tử. Vậy $M_\mathrm{u} = N_\mathrm{A}m_\mathrm{u}$. Bảng năm 2022 cho 1,00000000105(31) g/mol [@mohr2025]. Số này lớn hơn một 1,05 phần tỉ, tức 3,4 lần độ không đảm bảo.

*Trước đó.* Bảng năm 2018 có 0,99999999965(30) g/mol [@codataolder2026].

*So sánh.* Giá trị đã dời đi 0,00000000140 g/mol. Tính bằng độ không đảm bảo của năm 2018, đó là
$$ \frac{\qty{0.00000000140}{}}{\qty{0.00000000030}{}} = \qty{4.7}{}. $$

*Nhìn lại.* Với cái cân của bạn, điều này chẳng là gì; @ex:usi-mole-2019 có phép tính. Với những người làm bảng năm 2018 thì nó nhiều. Khi các thanh là trung thực, một bước 4,7 hầu như không bao giờ được xảy ra.
:::

Vậy là chuyện cũ lặp lại, chỉ bốn năm sau cuộc bỏ phiếu lớn. Nguyên nhân chính là một hằng số trong tấm lưới, hằng số cấu trúc tinh tế, đã dời đi 4,5 lần độ không đảm bảo của nó. Có những phép đo mới, và chúng không hợp nhau. Nhóm đã làm độ không đảm bảo của các số liệu ấy lớn lên 2,5 lần [@mohr2025]. Bạn biết công cụ này từ @sec:con-seven-values. Con người vẫn quá tự tin, và điều tốt nhất có thể làm là nói ra điều đó trong bảng tiếp theo.

## Chính xác trong sách, không phải trong tay bạn {#sec:con-not-in-your-hand}

"Từ năm 2019, chúng ta biết chắc chắn tuyệt đối có bao nhiêu nguyên tử trong một gam." Bạn sẽ gặp câu này. Hãy thử nó với một gam đồng.

Số nguyên tử đồng trong khối lượng $m$ là $N = m N_\mathrm{A}/M$. Bây giờ $N_\mathrm{A}$ không có độ không đảm bảo. Nhưng còn hai chữ cái nữa. Khối lượng mol của đồng là 63,546(3) g/mol, vì đồng từ những nơi khác nhau có phần của hai đồng vị khác nhau. Nếu mọi giá trị trong khoảng này đều có khả năng như nhau, thì độ không đảm bảo đo chuẩn là $0{,}003/\sqrt{3}$, tức 27 phần triệu. Và bạn đã phải cân gam đồng của mình. Một cái cân tốt có 0,1 mg, tức 100 phần triệu.

::: figure fig:con-atoms-in-a-gram {fig=f3-13-atoms-in-a-gram width=1}
Bảng thành phần cho số nguyên tử trong một gam đồng. Dòng đã trở thành chính xác thì không có độ dài, và chẳng ai thấy thiếu nó.
:::

Gộp lại là 104 phần triệu (@fig:con-atoms-in-a-gram). Gam đồng của bạn có $9{,}4768\times10^{21}$ nguyên tử, và con số này chưa chắc đến khoảng $10^{18}$, tức một tỉ tỉ nguyên tử.

Còn trước năm 2019? Bảng năm 2014 cho $N_\mathrm{A}$ với 12 phần *tỉ*. Trong một bảng thành phần có dòng 100 phần triệu, bạn sẽ không bao giờ nhận ra nó. Cuộc bỏ phiếu không thay đổi gì trong kết quả của bạn, cả giá trị lẫn độ không đảm bảo. Nó dành cho những người cần một kilôgam, chứ không dành cho người cần một gam đồng.

Con số chính xác nào cũng thế. Một giây có đúng 9 192 631 770 chu kì của nguyên tử caesium, vậy mà không có hai đồng hồ nào chạy khớp nhau mãi mãi. Định nghĩa là chính xác. Mỗi bản sao của nó là một phép đo.

::: check chk:numbers-that-we-fixed
1. Những thứ nào sau đây còn có thể thay đổi trong bảng tiếp theo: $R$, $F$, khối lượng của electron, $h$, khối lượng mol của carbon-12, $G$?
2. Một quả cầu mới cho $N_\mathrm{A}$ cao hơn 40 phần tỉ. Thể tích, ô mạng và khối lượng mol của nó đã được kiểm tra và đều đúng. Bạn nghi ngờ điều gì?
3. Trước năm 2019, điểm ba của nước đúng bằng 273,16 K. Bây giờ nó là bao nhiêu, và với độ không đảm bảo nào? Trong hình có con số bạn cần.
4. Bạn có một gam vàng, nguyên tố chỉ có một đồng vị bền. Dòng nào trong bảng thành phần của đồng biến mất, và điều đó có giúp bạn nhiều không?
:::
