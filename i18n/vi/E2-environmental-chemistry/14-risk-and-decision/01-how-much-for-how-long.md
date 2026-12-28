---
title: Bao nhiêu, trong bao lâu
source: content/E2-environmental-chemistry/14-risk-and-decision/01-how-much-for-how-long.md
source_hash: e4b6697e
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một con sư tử và một con chó nhỏ {#sec:jdg-hazard}

Một con sư tử trong chuồng giết được người. Một con chó nhỏ ngoài phố thì chẳng làm được gì nhiều. Trên đường đến trường, bạn muốn gặp con nào hơn? Phần lớn mọi người chọn con sư tử, nếu cái chuồng tốt.

::: figure fig:jdg-hazard {fig=e2-14-hazard-and-risk width=1}
Điều nó *có thể* gây ra thì đi lên. Bạn *gặp* nó thường đến mức nào thì đi sang phải. Con sư tử trong chuồng đứng cao và ở tít bên trái. Con chó nhỏ trên đường đứng thấp và ở tít bên phải. Rủi ro tăng dần về phía góc trên bên phải. Hình vẽ không có con số.
:::

Trong chữ "nguy hiểm" có hai câu hỏi ẩn mình. Thứ này gây ra được điều gì? Đó là mối nguy hiểm, và nó thuộc về chính thứ ấy. Khả năng nó gây ra điều ấy cho *tôi*, ở đây, trong năm nay, là bao nhiêu? Cái đó tuỳ vào cái chuồng.

::: definition def:jdg-risk (Rủi ro) {lean="none: một định nghĩa"}
**Rủi ro** là một tác hại cùng với xác suất nó xảy ra, cho một nhóm người đã nêu rõ, trong một khoảng thời gian đã nêu rõ.
:::

Vậy một rủi ro không có nhóm người và không có thời gian thì chưa nói xong. "Rủi ro là một phần 10 000" chưa nói lên điều gì. Một phần 10 000 *số người*? Trong một *năm*, hay trong cả đời? Với một đời 70 năm, tính cho mỗi năm thì cái thứ hai nhỏ hơn cái thứ nhất 70 lần.

Cũng vì thế mà một danh sách "các chất nguy hiểm" không bảo được bạn phải làm gì. Đó là một danh sách sư tử. Nó không nói cái chuồng nào đang mở.

## Một cái cốc trở thành một con số {#sec:jdg-dose}

Với một chất ở trong nước, cuộc gặp gỡ có một con số. Người ta gọi nó là *liều*: bao nhiêu đi vào cơ thể, tính cho mỗi kilôgam của cơ thể ấy, trong một ngày.

$$ \text{liều mỗi ngày} = \frac{\text{nồng độ} \times \text{lượng nước uống trong một ngày}}{\text{khối lượng cơ thể}} $$ {#eq:jdg-dose}

::: figure fig:jdg-three-views {fig=e2-14-three-views-dose width=1}
Ba cách nhìn một cái cốc. Bạn thấy gì: nước trong. Các hạt: giữa vô số phân tử nước có vài phân tử mang arsenic, thưa hơn nhiều so với mọi hình có thể vẽ. Kí hiệu: một nồng độ, một thể tích và một khối lượng, và điều suy ra từ đó.
:::

::: example ex:jdg-two-glasses (Hai người bên một bàn ăn)
Ở Linden Hạ, một phụ nữ nặng 60 kg uống 2 L nước mỗi ngày. Con trai cô nặng 15 kg uống 1 L. Nước có 11 µg/L arsenic. Ai nhận nhiều hơn?

Trước hết hãy đoán. Cô uống gấp đôi, vậy liều của cô gấp đôi liều của con?

Phép tính.
$$ \frac{11 \times 2}{60} = \qty{0.37}{}\ \text{µg}\ \text{cho mỗi kg trong một ngày}, \qquad \frac{11 \times 1}{15} = \qty{0.73}{}\ \text{µg}\ \text{cho mỗi kg trong một ngày}. $$

*Điều này có nghĩa là:* cô nuốt vào nhiều hơn, còn cậu bé có liều cao hơn. Tính trên mỗi kilôgam, trẻ em uống nhiều hơn người lớn. Một giới hạn đặt ra cho một người đàn ông nặng 70 kg không tự mình biết điều đó. Khi người ta đặt ra giới hạn, phải có ai đó nghĩ đến đứa trẻ.
:::

::: figure fig:jdg-glasses {fig=e2-14-dose-from-a-glass width=1}
Hai người trong @ex:jdg-two-glasses. Các giọt cho thấy lượng arsenic của một ngày, mỗi giọt là 2 µg: 22 µg trong 2 L, và 11 µg trong 1 L. Các thanh cho thấy liều cho mỗi kilôgam. Tính ra.
:::

Liều của một ngày chưa phải là toàn bộ câu chuyện. Với arsenic, tác hại mà người ta tranh luận chỉ đến sau nhiều thập niên (@sec:hgm-people). Một cốc nước trong một kì nghỉ và một cốc mỗi ngày suốt bốn mươi năm có cùng một nồng độ và cùng một liều cho ngày hôm ấy. Vì thế câu hỏi "bao nhiêu?" cần thêm câu thứ hai: "trong bao lâu?" Ở đây chúng tôi không nói gì về nước nhà bạn hay về sức khoẻ của bạn. Nếu bạn có một câu hỏi như vậy, cơ quan y tế công cộng nơi bạn ở là nơi để hỏi.

## Thẳng hay cong? {#sec:jdg-line-or-slope}

Bây giờ đến câu hỏi khó nhất của chương, và đó là một câu hỏi của hoá học và sinh học. Chúng ta biết điều gì đã xảy ra với những người nhận liều *cao*, vì có đủ nhiều người như thế để đếm. Với một phần mười liều ấy thì điều gì xảy ra? Với một phần trăm thì sao?

Hãy lấy lại 11 µg/L. Năm 2001, EPA, cơ quan môi trường của Hoa Kỳ, ước tính rủi ro của thứ nước có 10 µg/L. Câu trả lời là từ 0,6 đến 3 ca ung thư trên 10 000 người, cho cả đời [@epaarsenicrule2001]. Muốn thấy ít ca như thế giữa mọi ca ung thư mà đằng nào người ta cũng mắc, bạn phải so sánh nhiều triệu người trong nhiều thập niên. Chưa ai làm việc này. Cũng không ai làm được. Con số ấy là *tính ra*, từ những người đã uống thứ nước có vài trăm micrôgam trong một lít.

Để đi từ đó đến đây, bạn phải kẻ một đường qua một vùng không có điểm nào. Và bạn phải chọn hình dạng cho nó.

::: figure fig:jdg-line-or-slope {fig=e2-14-line-or-slope width=1}
Cùng bốn điểm, tự nghĩ ra, và ba cách để đi tiếp về bên trái. Thẳng về số 0: nửa liều, nửa tác hại. Có một đoạn bằng trước: dưới một liều nào đó, cơ thể sửa chữa được mọi thứ. Cong theo chiều kia: những bước đầu gây hại nhiều nhất. Các điểm không chọn được. Một chấm là một điểm đo, một đường là một mô hình.
:::

- *Thẳng về số 0.* Nếu một phân tử có thể khởi đầu tác hại trong một tế bào, thì một nửa số phân tử chỉ gây ra một nửa số ca. Người ta thường lấy đường này cho những chất làm thay đổi gene.
- *Có một đoạn bằng trước.* Cơ thể có khả năng sửa chữa và có dự trữ. Nếu tác hại chỉ bắt đầu khi việc sửa chữa không theo kịp, thì có một liều mà dưới đó không có gì xảy ra.
- *Dốc trước.* Ở liều thấp, mỗi bước có thể gây ra *nhiều hơn* chính bước ấy ở phía trên. Nghe thì có vẻ sai, và ở mục sau bạn sẽ thấy người ta đo được điều đó.

::: figure fig:jdg-both-ends {fig=e2-14-both-ends-of-a-curve width=1}
Vài chất gây hại ở cả hai đầu. Không có muối thì không dây thần kinh nào hoạt động, mà quá nhiều muối cũng hại. Vì thế, với một chất mà cơ thể *cần*, câu "càng ít càng tốt" là sai. Arsenic và chì không nằm trong danh sách này: người ta không biết chì có ích gì trong cơ thể người. Hình vẽ không có con số.
:::

Với arsenic, hội đồng năm 2001 không biết đường nào là đúng. Vì thế cơ quan ấy lấy đường thẳng, và đặt *mục tiêu* cho nước uống ở số 0 [@epaarsenicrule2001]. Hãy nhớ bước này. Nó không phải là một phép đo. Nó là một quy tắc cho trường hợp không ai biết, và @sec:jdg-precaution sẽ trở lại với nó.

::: check chk:jdg-dose
@fig:jdg-check-dose cho thấy ba người và ba cốc nước.

1. Xếp ba người theo thứ tự của liều.
2. Nước của một người có nồng độ gấp đôi nước của những người kia. Người này có liều cao nhất không?
3. Một người bạn nói: "Cho cả ba cùng một thứ nước thì cả ba có cùng một rủi ro." Hãy nêu hai điều mà người bạn ấy bỏ sót.
:::

::: figure fig:jdg-check-dose {fig=e2-14-check-dose width=1}
Cho @chk:jdg-dose. Ba người, khối lượng cơ thể của họ, lượng nước của họ trong một ngày, và trong nước có gì. Tự nghĩ ra.
:::
