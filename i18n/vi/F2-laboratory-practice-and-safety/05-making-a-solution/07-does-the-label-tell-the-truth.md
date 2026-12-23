---
title: Cái nhãn có nói thật không?
source: content/F2-laboratory-practice-and-safety/05-making-a-solution/07-does-the-label-tell-the-truth.md
source_hash: e0a48bcd
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chỉ dành cho phòng thí nghiệm của trường phổ thông hoặc đại học.** Trong thí nghiệm này không có chất nào tự nó gây nguy hiểm. Nó cần đồ thuỷ tinh cổ thon, một pipette có quả bóp và một cái cân tốt, cùng một người có thể chỉ cho bạn cách dùng. Trang này nói thí nghiệm cho thấy gì, hoạt động ra sao, và nên làm gì với các con số của nó. Bản hướng dẫn từng bước và kế hoạch an toàn là của phòng thí nghiệm nơi bạn làm. Các khối lượng dưới đây là mô phỏng: một chương trình làm ra chúng, và không ai đã cân những phần dung dịch này. Chưa có người nào làm thử trang này.

::: lab lab:mak-standard (Cái nhãn có nói thật không?) {kind=supervised data=salt-standards}

**Thí nghiệm cho thấy gì.** Sáu người, mỗi người pha 250 mL dung dịch sodium chloride 1,000 mol/L. Một người khác kiểm tra sáu bình bằng một pipette và một cái cân. Hai trong số các bình có lỗi mà phép kiểm tra tìm ra được. Hai bình nữa cũng có lỗi, và phép kiểm tra không nói gì về chúng.

**Ý tưởng.** Một dung dịch chuẩn đáng giá đến đâu là tuỳ câu trả lời cho câu hỏi người ta biết nó rõ đến đâu (@def:mak-standard-solution). Nước muối nặng hơn nước. Một pipette lần nào cũng cho ra cùng thể tích thì cho 24,92 g nước và 25,94 g dung dịch. Một gam chênh lệch ấy là do muối. Vậy người thứ hai không cần hoá học để kiểm tra, chỉ cần cùng một pipette và cùng một cái cân, trước hết với nước rồi đến dung dịch. Từ các khối lượng riêng đã đo [@rogers1982], nồng độ ở gần 1 mol/L là

$$ c = \qty{1.000}{mol/L} + \frac{m_\text{dd}/m_\text{nước} - \qty{1.0405}{}}{\qty{0.0395}{}}\ \unit{mol/L}, $$ {#eq:mak-check-by-mass}

trong đó $m_\text{dd}$ là khối lượng của một phần dung dịch và $m_\text{nước}$ là khối lượng của một phần nước. Công thức đúng từ 0,9 đến 1,05 mol/L ở 20 °C.

::: safety {ghs=GHS07}

Hãy đọc phần này trước.

- **Chất:** sodium chloride. Chín trong mười báo cáo gửi cơ quan quản lí hoá chất của châu Âu không xếp nó vào nhóm nguy hiểm nào, còn những báo cáo khác nói nó gây kích ứng mắt [@pubchem2026]. Hình cảnh báo cho điều này là dấu chấm than. Nếu dung dịch dính vào mắt, hãy rửa ngay dưới vòi nước chảy với thật nhiều nước, gọi số cấp cứu hoặc trung tâm chống độc trong lúc đang rửa, và không ngừng rửa cho đến khi họ bảo ngừng. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113. Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113. Không ai nếm dung dịch, vì đồ thuỷ tinh của phòng thí nghiệm trước đó đã đựng những thứ khác.
- **Mối nguy hiểm:** thuỷ tinh mỏng. Một pipette hay cổ một chiếc bình có thể gãy trong tay và cứa rất sâu. Người đã qua huấn luyện chỉ cách gắn quả bóp, với bàn tay cầm pipette sát ngay đầu gắn quả bóp. Bị đứt tay thì báo ngay cho người ấy.
- **Không bao giờ dùng miệng.** Hút pipette thì dùng quả bóp, kể cả khi trong đó chỉ có nước muối (@sec:wei-pipette).
- **Đeo:** kính bảo hộ suốt buổi, vì trong phòng còn có người khác đang làm việc.
- **Đổ bỏ:** phòng thí nghiệm cho biết dung dịch phải bỏ vào đâu. Thuỷ tinh vỡ có thùng riêng.

:::

**Các khối lượng mô phỏng.** Các phần của một bình được lấy lần lượt, phần đầu tiên lấy ở trên cùng.

| Bình | Muối, theo sổ ghi, g | Phần thứ nhất, g | Phần thứ hai, g |
| --- | --- | --- | --- |
| nước | không có | 24,914 | 24,917 |
| A | 14,61 | 25,920 | 25,926 |
| B | 14,62 | 25,930 | 25,927 |
| C | 14,61 | 25,874 | 25,947 |
| D | 14,16 | 25,893 | 25,889 |
| E | 14,61 | 25,916 | 25,920 |
| F | 14,61 | 25,915 | 25,916 |

**Việc của bạn.**

1. Mỗi người cần bao nhiêu muối? Hãy tính nồng độ mà mỗi cuốn sổ hứa hẹn.
2. Tính nồng độ của cả mười hai phần bằng @eq:mak-check-by-mass. Với $m_\text{nước}$, hãy lấy trung bình của hai phần nước.
3. Ở một bình, hai phần không khớp nhau. Người ấy đã quên điều gì? Trung bình của hai phần ấy có giá trị gì không?
4. Có một bình quá loãng, mà hai phần của nó lại khớp nhau. Hãy nhìn vào sổ. Chuyện gì đã xảy ra?
5. Lần nào pipette cũng cho ra cùng thể tích, sai lệch khoảng 0,006 mL. Trung bình của hai phần cho biết nồng độ chính xác đến đâu?
6. Kiểm tra xong, hai người kể chuyện gì đã hỏng ở bàn của mình. E đổ nước cao hơn vạch 3 mm, trong cái cổ rộng 15 mm. F không tráng cốc và bỏ lại trong đó 1 phần trăm số muối. Bạn có thể nhìn ra điều đó trong các con số không?
7. A đã pha dung dịch tốt đến đâu, nếu khối lượng đúng đến 0,01 g, bình đúng đến 0,12 mL, và muối tinh khiết đến 0,1 phần trăm? Hãy so với câu trả lời cho câu 5.

:::

## So sánh

Hãy tự làm xong phần của bạn trước.

- **Kế hoạch.** $\qty{1.000}{mol/L} \times \qty{0.250}{L} \times \qty{58.44}{g/mol} = \qty{14.61}{g}$. Sổ của B hứa 1,001 mol/L và sổ của D hứa 0,969 mol/L. Bốn cuốn còn lại hứa 1,000.
- **Mười hai phần**, tính bằng mol/L:

| Bình | Thứ nhất | Thứ hai | Trung bình |
| --- | --- | --- | --- |
| A | 0,995 | 1,001 | 0,998 |
| B | 1,006 | 1,002 | 1,004 |
| C | 0,949 | 1,023 | 0,986 |
| D | 0,968 | 0,964 | 0,966 |
| E | 0,991 | 0,995 | 0,993 |
| F | 0,990 | 0,991 | 0,991 |

- **C chưa được trộn đều.** Phần thứ nhất lấy ở trên cùng nên loãng, và phần thứ hai thì đặc. Giữa chúng là 0,074 mol/L, còn ở các bình khác thì hai phần chỉ khác nhau từ 0,006 trở xuống. Chương trình đã cho cả bình này 1,000 mol/L. Nhưng trung bình của hai phần không phải là trung bình của cả bình, nên nó chẳng đáng giá mấy. Cách chữa chỉ mất một phút: lật ngược bình mười lần rồi lấy hai phần mới.
- **D đã cân nhầm số.** Kế hoạch ghi 14,61 còn sổ ghi 14,16. Hai chữ số đã đổi chỗ cho nhau. Người ấy pha dung dịch rất tốt và ghi trung thực đúng số mà cân hiện ra, và phép kiểm tra khớp với cuốn sổ: 0,966 so với 0,969. Cái nhãn sai, và cuốn sổ đúng. Nếu D đã viết 14,61 vì kế hoạch là thế thì sẽ chẳng bao giờ có ai tìm ra vì sao bình ấy loãng.
- **Phép kiểm tra tốt đến đâu?** 0,006 mL dung dịch nặng 6 mg. Như thế làm tỉ số thay đổi 0,00025, và nồng độ của một phần thay đổi 0,006 mol/L. Trung bình của hai phần tốt hơn $\sqrt{2}$ lần, nhưng nước cũng có sai số như vậy, và nó cũng vào phép tính. Vậy trung bình đúng đến khoảng 0,006 mol/L, tức là 0,6 phần trăm.
- **E và F.** Cái lỡ tay của E làm dung dịch loãng hơn 0,2 phần trăm, thấp hơn nhiều so với 0,6. Cái lỡ tay của F là 1 phần trăm. Bình của F cho 0,991 mol/L, thấp hơn một lần rưỡi sai số. Bạn có thể nghi ngờ, như trong @fig:mak-lab-check, nhưng bình của E cũng có con số gần như thế. Phép kiểm tra không phân biệt được hai bình này.
- **Pha tốt đến đâu?** Các phần là 0,07; 0,05 và 0,1 phần trăm, và quy tắc các bình phương cho 0,13 phần trăm. Vậy một người cẩn thận pha dung dịch này tốt hơn bốn hay năm lần so với mức mà người thứ hai kiểm tra được.

::: figure fig:mak-lab-check {fig=f2-05-lab-standard-check width=1}
Mười hai phần mô phỏng. Vòng tròn là các phần thứ nhất và chấm đặc là các phần thứ hai. Dấu chữ thập là điều cuốn sổ hứa hẹn, và dải màu là sai số của trung bình hai phần.
:::

Kiểm tra để làm gì, nếu việc pha còn tốt hơn? Nó tìm ra những cái lỡ tay. Một chữ số sai chỗ, một bình chưa trộn, một cái lọ nhầm: không thứ nào hiện ra trong tổng của những sai số nhỏ, vì phép tính tổng ấy tin rằng mọi việc đã làm đúng kế hoạch. Còn những lỗi nhỏ của một bàn tay cẩn thận thì phải tìm theo cách khác. Bạn tránh chúng ở từng bước, vì sau đó chẳng có gì trong bình kể lại cho bạn nữa.

## Thay đổi một điều

- Sáu bình có nồng độ 0,150 mol/L thay cho 1,000 mol/L. Bây giờ một phần chỉ nặng hơn nước 0,16 g. Độ dốc của khối lượng riêng gần như không đổi. Phép kiểm tra đúng đến bao nhiêu phần trăm? Chúng tôi được khoảng 4 phần trăm.
- Lấy bốn phần nước thay cho hai thì có hơn không? Còn mười phần của mỗi dung dịch? Bạn sẽ đòi điều nào trước?
- Trong phòng là 20 °C, còn dung dịch của A lấy từ một cái tủ ở 26 °C. Giữa hai nhiệt độ ấy nước nở 0,14 phần trăm. Điều này đẩy kết quả về phía nào, và nó lớn hơn hay nhỏ hơn sai số của pipette?
