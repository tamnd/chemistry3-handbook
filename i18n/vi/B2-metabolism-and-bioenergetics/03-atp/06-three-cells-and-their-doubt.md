---
title: Ba tế bào và độ không đảm bảo của chúng
source: content/B2-metabolism-and-bioenergetics/03-atp/06-three-cells-and-their-doubt.md
source_hash: 3f444dd3
translator: agent:vi-2026-12
reviewed_by: ""
---

## Vì sao không có bài thực hành ở nhà {#sec:adp-no-home-lab}

Chương này không có bài thực hành nào với đồ vật trên bàn. ATP và các enzyme của nó thuộc về phòng thí nghiệm, và không thứ gì trong bếp cho thấy được chúng. Một thứ chỉ trông giống ATP thì sẽ dạy bạn điều sai. Vì vậy bạn nhận các con số thật, và một câu hỏi mà con số nào cũng nên được hỏi: *bạn chắc đến đâu?*

## Một cái giá chắc đến đâu? {#sec:adp-lab}

**Chưa có người nào làm thử.** Một tác tử AI viết bài thực hành này và tính các phép tính bằng một chương trình. Chưa ai làm trọn bài này.

::: lab lab:adp-three-cells (Ba tế bào và độ không đảm bảo của ba con số) {kind=data data=three-cells}

Bạn cần giấy, bút chì và một thứ tính được logarit. Không dùng chất nào, nên bạn không cần kính bảo hộ. Bài này mất khoảng 40 phút.

*Câu hỏi.* Hai tế bào thật trong @ex:adp-three-cells có −47,9 và −55,0 kJ/mol. Mỗi con số đứng trên ba nồng độ, và phải có ai đó đã đo chúng. Sự chênh lệch giữa hai tế bào có chắc không? Và nên đo nồng độ nào trong ba nồng độ cho tốt hơn?

*Độ không đảm bảo.* Ta lấy như sau, và đây là giả định của chúng tôi cho bài này. ATP và phosphate được biết đến 10 phần trăm. ADP thì chỉ được biết đến một hệ số 2. Có lí do cho sự khác nhau ấy. ADP hiếm, và nhiều protein giữ lấy nó. Nếu bạn mở một tế bào ra và đếm tất cả ADP, bạn đếm luôn phần đang bị giữ. Nhưng chỉ phần tự do mới thuộc về $Q$.

1. **Đoán trước.** Trong ba độ không đảm bảo, cái nào làm $\Delta G$ xê dịch nhiều nhất? Bao nhiêu kJ/mol?
2. Tính $\Delta G$ cho hai tế bào đầu bằng @eq:adp-cell-gibbs, và so với ví dụ.
3. **Mỗi lần chỉ đổi một con số.** Trong hồng cầu, tăng ATP thêm 10 phần trăm và tính lại. Trở về như cũ. Tăng phosphate thêm 10 phần trăm. Trở về như cũ. Gấp đôi ADP. Rồi giảm nó còn một nửa. Ghi lại bốn thay đổi.
4. Làm như thế với *E. coli*. Bạn nhận ra điều gì?
5. **Gộp lại.** Ba độ không đảm bảo không dính dáng gì đến nhau thì cộng theo bình phương: $u = \sqrt{u_1^2 + u_2^2 + u_3^2}$.
6. **Trả lời câu hỏi.** Vẽ hai tế bào thành hai điểm có độ không đảm bảo trên một vạch chia theo kJ/mol. Hai thanh có chồng lên nhau không?

:::

## Chúng tôi tìm thấy gì {#sec:adp-lab-found}

| Thay đổi | $\Delta G$ thay đổi |
| --- | -----: |
| ATP cao hơn 10 phần trăm | −0,25 kJ/mol |
| phosphate cao hơn 10 phần trăm | +0,25 kJ/mol |
| ADP gấp đôi | +1,79 kJ/mol |
| ADP còn một nửa | −1,79 kJ/mol |

Ở cả hai tế bào, các thay đổi đều như nhau. Cùng một hệ số trong $Q$ thì cho cùng một bước năng lượng, bất kể bạn bắt đầu từ đâu, vì logarit biến hệ số thành bước. Vậy độ không đảm bảo cũng như nhau:

$$ u = \sqrt{\qty{0.25}{}^2 + \qty{0.25}{}^2 + \qty{1.79}{}^2} = \qty{1.8}{kJ/mol}. $$

Hai độ không đảm bảo nhỏ biến mất trong tổng. Gần như tất cả đến từ ADP (@fig:adp-data-doubts).

::: figure fig:adp-data-doubts {fig=b2-03-data-doubts width=1}
$\Delta G$ của ATP trong ba tế bào, với độ không đảm bảo của bài thực hành. Các thanh được tính từ độ không đảm bảo giả định của nồng độ, không phải là sai số đo được. Tế bào thứ ba là tự đặt ra.
:::

- **Sự chênh lệch có chắc không?** Hai tế bào thật cách nhau 7,1 kJ/mol, và mỗi tế bào có độ không đảm bảo 1,8. Hai thanh không chồng lên nhau. Nếu độ không đảm bảo của ADP là một hệ số 10 thì chúng đã chồng lên nhau.
- **Nên đo cái gì cho tốt hơn?** ADP. Nhà hoá học nào đo ATP chính xác gấp đôi thì chẳng được thêm gì.
- **Nếu phần lớn ADP đang bị giữ thì sao?** Khi ấy ADP tự do thấp hơn con số trong bảng, và cú rơi thật *lớn hơn*. Trong cơ lúc nghỉ ở @sec:adp-ten-seconds, ADP tự do là khoảng 0,009 mmol/L. Như thế thấp hơn nhiều so với số của hai tế bào đầu trong bảng.

## Bài này không nói được gì {#sec:adp-lab-limits}

Các con số của vi khuẩn và của hồng cầu đến từ hai nguồn khác nhau, và những người đo chúng đã làm theo những cách khác nhau. Với vi khuẩn, phosphate không được đo trong cùng công trình mà lấy từ một công trình cũ hơn [@bennett2009].

Ta cũng dùng −30,5 kJ/mol cho 25 °C và cho một lượng magnesium ở mọi tế bào (@sec:adp-four-charges). Một bộ sưu tập mở các con số lấy −37,6 thay cho −30,5, và với gần như cùng những nồng độ ấy, nó được −54 cho *E. coli*, còn ta được −48 [@bionumbersatp2026]. Sai số này lớn hơn mọi thanh trong hình! Nhưng nó dời tất cả đi cùng nhau. Nó không đổi chuyện tế bào nào nằm thấp hơn. Vậy chỉ so hai tế bào khi dùng cùng một giá trị chuẩn, và đừng viết −54,97.
