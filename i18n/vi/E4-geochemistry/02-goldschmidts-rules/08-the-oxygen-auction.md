---
title: Phiên đấu giá oxygen
source: content/E4-geochemistry/02-goldschmidts-rules/08-the-oxygen-auction.md
source_hash: d2137044
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Đây là một trò chơi với thẻ giấy cho hai đến sáu người. Bạn cần 28 mảnh giấy, một cây bút chì và nửa giờ. Thời gian là phỏng đoán. Một chương trình đã chơi trò này, và kết quả của nó nằm ở bên dưới.

@sec:gds-too-little-oxygen đã nói với bạn rằng các kim loại mạnh được oxygen, còn sắt được phần thừa. Nhưng không hành tinh nào có người điều khiển đấu giá. Các nguyên tử gặp nhau tình cờ, và không ai nhìn thấy cả danh sách. *Vậy thứ tự đúng có hiện ra không?* Hãy thử.

::: lab lab:gds-oxygen-auction (Phiên đấu giá oxygen) {kind=activity materials=none}

*Câu hỏi.* Oxygen được chia ngẫu nhiên, và sau đó mỗi lần chỉ có hai kim loại được mặc cả với nhau. Cuối cùng ai ngồi mà không có oxygen?

*Trước khi bắt đầu.* Hãy đoán: trong bốn thẻ sắt, cuối cùng có bao nhiêu thẻ có oxygen? Và có thể có bao nhiêu kết cục khác nhau?

| Thẻ | Giá trả, kJ | Thẻ | Giá trả, kJ |
| :--- | ---: | :--- | ---: |
| calcium | 603 | chromium | 351 |
| magnesium | 569 | sắt (bốn thẻ) | 245 |
| nhôm | 527 | nickel | 211 |
| titanium | 444 | đồng | 148 |
| silicon | 428 | vàng | không trả giá |
| manganese | 363 | | |

: Mười bốn thẻ kim loại. Giá trả là phần lợi mà kim loại có được với một mol nguyên tử oxygen, theo @fig:gds-ladder. Mỗi thẻ thay cho lượng kim loại vừa đủ dùng một mol nguyên tử oxygen.

*Việc của bạn.*

1. Viết mười bốn thẻ kim loại, và mười thẻ có chữ O.
2. Trộn các thẻ kim loại rồi bày thành một hàng, mặt có chữ lên trên. Đặt vàng lệch sang một bên, vì nó không lấy oxygen.
3. Bây giờ chia mười thẻ oxygen *một cách ngẫu nhiên* cho mười ba kim loại còn lại, mỗi kim loại một thẻ. Ba kim loại không được thẻ nào.
4. Chọn một kim loại bất kì chưa có oxygen và một kim loại bất kì đang có oxygen. Nếu kim loại *chưa có* trả giá cao hơn, nó lấy thẻ. Nếu không, không có gì xảy ra.
5. Làm tiếp cho đến khi không còn cuộc đổi nào như thế nữa. Đếm số cuộc đổi.
6. Gom mọi kim loại không có oxygen thành một đống. Đó là lõi của bạn.
7. Trộn lại và chơi lần thứ hai. Lõi có giống lần trước không?
8. Chơi một hành tinh chỉ có *bảy* thẻ oxygen, và một hành tinh có *mười bốn* thẻ. Với hành tinh thứ hai, bạn viết thêm bốn thẻ có chữ O.

*Các câu hỏi.*

- *(a)* Với mười thẻ oxygen, trong lõi có gì? Cả hai lần có giống nhau không?
- *(b)* Bạn đã cần bao nhiêu cuộc đổi? Vì sao con số này thay đổi, còn kết cục thì không?
- *(c)* Với bảy thẻ, trong lõi có gì? Nhìn từ bên ngoài, hành tinh này trông thế nào?
- *(d)* Điều gì xảy ra với mười bốn thẻ?
- *(e)* Các thẻ sắt đều giống nhau. Điều đó ảnh hưởng gì đến kết cục?

*Kết quả của chúng tôi, tính bằng một chương trình.* Với mỗi hành tinh, nó chia thẻ 100 000 lần và chọn mỗi cuộc đổi một cách ngẫu nhiên.

| | 7 thẻ oxygen | 10 thẻ oxygen |
| :--- | :--- | :--- |
| cuối cùng có oxygen | Ca, Mg, Al, Ti, Si, Mn, Cr | bảy thẻ ấy và ba thẻ sắt |
| trong lõi | bốn thẻ sắt, Ni, Cu, Au | một thẻ sắt, Ni, Cu, Au |
| số kết cục khác nhau | một | một |
| số cuộc đổi, trung bình | 5,7 | 3,5 |
| số cuộc đổi, nhiều nhất | 15 | 12 |

: Kết quả của chương trình. Việc chia thẻ và việc chọn là ngẫu nhiên, giá trả là số đo được.

*(a)* Một thẻ sắt, nickel, đồng và vàng, lần nào cũng thế.

*(b)* Trung bình ba hoặc bốn cuộc đổi, đôi khi không có cuộc nào. Con số tuỳ vào cách chia thẻ. Kết cục thì không, vì mỗi cuộc đổi đều hạ tổng năng lượng, và chỉ có một cách phân chia không thể hạ thêm được nữa.

*(c)* Cả bốn thẻ sắt, nickel, đồng và vàng. Đá không có sắt. Đá sẽ nhạt màu, và lõi sẽ lớn.

*(d)* Cả mười ba kim loại đều có oxygen, và còn thừa một thẻ. Không có lõi sắt. Vàng nằm một mình trong đá, và có oxygen tự do. Một hành tinh toàn gỉ.

*(e)* Bạn không thể nói thẻ sắt *nào* ở lại dạng kim loại, chỉ nói được bao nhiêu thẻ. Vậy sắt nằm ở cả hai nơi, và đó là điều bạn thấy trong @fig:gds-two-hearts.

*Bài này không cho thấy điều gì.* Trò chơi chỉ biết "có" và "không". Trong một hành tinh ở 3000 K, sự lựa chọn bớt gắt, và một ít nickel ở lại với oxygen (@sec:gds-nickel-changes-sides). Trò chơi không có lưu huỳnh, mà đồng thì sẽ về đó. Các lượng là tự nghĩ ra: một hành tinh thật có magnesium và silicon nhiều hơn titanium rất nhiều.
:::

**Thay đổi một điều.** Hãy thêm ba thẻ lưu huỳnh. Kim loại nào có lưu huỳnh thay cho oxygen thì trả cái giá của @fig:gds-soft. Bạn có nghĩ ra được luật chơi để cuối cùng đồng về với lưu huỳnh không?
