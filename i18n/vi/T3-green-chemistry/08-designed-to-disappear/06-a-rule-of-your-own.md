---
title: Một quy tắc của riêng bạn
source: content/T3-green-chemistry/08-designed-to-disappear/06-a-rule-of-your-own.md
source_hash: 416be820
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở @sec:dgr-rule, bạn nhận một quy tắc từ chúng tôi. Bây giờ bạn tự làm một cái, và tìm xem nó có ra gì không. Để làm việc này bạn cần một cây bút chì và cái bảng dưới đây, không cần cái lọ nào và cũng không cần con sông nào.

**Chưa có người nào làm thử.** Bài này cần giấy và bút chì. Một chương trình đã làm các phép đếm, và chưa có lớp học nào thử nó.

::: lab lab:dgr-rule-on-trial (Đưa một quy tắc ra thử) {kind=data data=T3/ready-in-28-days materials=none}
**Câu hỏi.** Một quy tắc có nhiều nhất ba dấu hiệu có thắng được câu trả lời "không bao giờ" không?

**Dữ liệu.** Bộ dữ liệu "QSAR biodegradation" có 1055 chất kèm kết quả của một phép thử [@ucibiodeg2013]. Chúng tôi dùng hai phần của nó. Trên 837 chất đầu tiên, bạn *làm ra* quy tắc của mình. 218 chất còn lại nằm dưới bàn tay bạn cho đến cuối. Trên chúng, bạn *thử* nó.

Chúng tôi đã hỏi bốn câu về mỗi công thức: nó có nguyên tử halogen, có carbon với bốn hàng xóm carbon, có nguyên tử nitơ, có vòng không? Như vậy có mười sáu loại chất.

| Halogen | Bốn hàng xóm | Nitơ | Vòng | Nhanh | Không nhanh |
| :--: | :--: | :--: | :--: | ---: | ---: |
| không | không | không | không | 115 | 27 |
| không | không | không | có | 91 | 83 |
| không | không | có | không | 32 | 36 |
| không | không | có | có | 30 | 164 |
| không | có | không | không | 2 | 25 |
| không | có | không | có | 4 | 31 |
| không | có | có | không | 0 | 4 |
| không | có | có | có | 0 | 13 |
| có | không | không | không | 6 | 22 |
| có | không | không | có | 3 | 63 |
| có | không | có | không | 0 | 1 |
| có | không | có | có | 1 | 50 |
| có | có | không | không | 0 | 15 |
| có | có | không | có | 0 | 11 |
| có | có | có | không | 0 | 1 |
| có | có | có | có | 0 | 7 |

**Cách làm.**

1. Cộng cả hai cột. Trên 837 chất, "không bao giờ" đúng bao nhiêu lần?
2. Thử quy tắc có một dấu hiệu: "có, nếu không có nguyên tử halogen". Những hàng nào nhận chữ có? Đếm bốn ô: có mà đúng, có mà sai, không mà sai, không mà đúng.
3. Tính phần câu trả lời đúng. So với bước 1. Bạn có ngạc nhiên không?
4. Bây giờ hãy chọn nhiều nhất ba dấu hiệu. Viết quy tắc của bạn ra bằng lời *trước khi* đếm.
5. Đếm bốn ô và phần đúng của nó. Bạn được đổi quy tắc ba lần.
6. Viết ra điều bạn dự đoán cho 218 chất mới: phần đúng như cũ, tốt hơn hay kém hơn?
7. Lật trang và thử quy tắc cuối cùng của bạn trên bảng thứ hai. Đừng đổi nó nữa.

**Bạn ghi lại gì.** Một quy tắc bằng lời, hai bộ bốn ô, hai phần đúng.
:::

## Những chất mà bạn chưa thấy {#sec:dgr-lab-new-ones}

| Halogen | Bốn hàng xóm | Nitơ | Vòng | Nhanh | Không nhanh |
| :--: | :--: | :--: | :--: | ---: | ---: |
| không | không | không | không | 25 | 5 |
| không | không | không | có | 24 | 25 |
| không | không | có | không | 7 | 12 |
| không | không | có | có | 8 | 40 |
| không | có | không | không | 3 | 1 |
| không | có | không | có | 1 | 11 |
| không | có | có | không | 0 | 0 |
| không | có | có | có | 0 | 4 |
| có | không | không | không | 3 | 7 |
| có | không | không | có | 1 | 19 |
| có | không | có | không | 0 | 0 |
| có | không | có | có | 0 | 6 |
| có | có | không | không | 0 | 5 |
| có | có | không | có | 0 | 6 |
| có | có | có | không | 0 | 3 |
| có | có | có | có | 0 | 2 |

::: figure fig:dgr-cards {fig=t3-08-three-hundred-cards width=1}
218 chất của bảng thứ hai dưới dạng một bức tường chấm, mỗi chất một chấm. Chấm đặc là chất phân huỷ nhanh, vòng rỗng là chất không nhanh. Chúng đứng theo thứ tự các hàng của bảng. Bốn ô vuông cho biết các dấu hiệu. *Cl* thay cho một halogen bất kì, *4 C* thay cho một nguyên tử carbon có bốn hàng xóm.
:::

## Chúng tôi đã tìm thấy gì {#sec:dgr-lab-found}

Hãy che phần này cho đến khi bạn có hai phần đúng của mình.

*Bước 1.* 284 chất phân huỷ nhanh và 553 chất thì không. "Không bao giờ" đúng trong 66,1 phần trăm.

*Bước 2 và 3.* Tám hàng đầu nhận chữ có: 274 đúng và 383 sai. Mười chất nhanh nhận chữ không. Phần đúng là $(274 + 170)/837 = 53{,}0$ phần trăm. Như thế *kém hơn* "không bao giờ". Vậy mà một nguyên tử halogen là lí do đơn lẻ tốt nhất để nói không. Chuyện rắc rối nằm ở nửa kia của quy tắc. "Không có halogen" không phải là lí do để nói có.

*Bước 4 và 5.* Đây là vài quy tắc trên bảng thứ nhất.

| Nói có, nếu không có ... | Có mà đúng | Có mà sai | Không mà sai | Không mà đúng | Phần đúng |
| -------------------------------- | ---: | ---: | ---: | ---: | ---: |
| vòng | 155 | 131 | 129 | 422 | 68,9 |
| bốn hàng xóm, vòng | 153 | 86 | 131 | 467 | 74,1 |
| halogen, bốn hàng xóm, vòng | 147 | 63 | 137 | 490 | 76,1 |
| halogen, bốn hàng xóm, nitơ | 206 | 110 | 78 | 443 | 77,5 |

Với bốn dấu hiệu này, không gì thắng được hàng cuối. Bạn có thể thấy vì sao. Trong bảng lớn, chỉ hai hàng đầu có nhiều chất nhanh hơn chất khác, và quy tắc cuối nói có với đúng hai hàng này.

*Bước 7.* Trên 218 chất mới, quy tắc cuối đúng trong 75,7 phần trăm, và "không bao giờ" trong 67,0. Vậy phần được thêm là 9 trên 100, không còn là 11.

## Chắc đến đâu? {#sec:dgr-lab-sure}

Bạn chọn quy tắc của mình *vì* nó tốt trên bảng thứ nhất. Một phần may mắn của nó thuộc về bảng ấy và không đi theo sang nơi khác. Vì thế 218 chất kia phải nằm yên dưới bàn tay bạn. Ai nhìn chúng, đổi quy tắc rồi lại nhìn thì đã dùng hết chúng rồi.

Bảng thứ hai nhỏ. Nếu một quy tắc đúng 165 trên 218 và một quy tắc khác đúng 160 thì chỗ khác nhau ấy không đủ để dựa vào. Nếu rút lại 218 chất khác, con số sẽ xê dịch chừng sáu lên hoặc xuống.

Và có những điều cái bảng không biết: nhiệt độ, nơi chốn, các mảnh. Nó có một câu trả lời cho mỗi công thức, từ những cái lọ với một loại bùn. Mọi điều @sec:dgr-pass nói về một phép thử cũng đúng cho một nghìn phép thử.

## Bạn thấy gì, các hạt làm gì, kí hiệu nói gì

**Bạn thấy:** một cái bảng với có và không. Trong đó không chất nào có tên.

**Các hạt:** một enzyme gặp một phân tử. Nếu một nguyên tử chlorine nằm ở chỗ lẽ ra là một nguyên tử hydrogen thì enzyme không khớp, hoặc nó khớp mà không kéo được. Quy tắc của bạn là một bức tranh thô về cuộc gặp này.

**Các kí hiệu:** số câu đúng chia cho tất cả, và bên cạnh nó là phần đúng của câu trả lời lười.
