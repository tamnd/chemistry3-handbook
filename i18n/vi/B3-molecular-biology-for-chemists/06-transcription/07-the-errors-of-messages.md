---
title: Các lỗi của lời nhắn
source: content/B3-molecular-biology-for-chemists/06-transcription/07-the-errors-of-messages.md
source_hash: 9fe28da8
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một tờ giấy kẻ ô và một máy tính bỏ túi có phím luỹ thừa.

## Câu hỏi {#sec:trx-data-question}

Một lời nhắn được dài đến đâu, nếu muốn một nửa số lời nhắn không có lỗi? Tôi đoán khoảng ______ chữ.

::: lab lab:trx-errors-of-messages (Các lỗi của lời nhắn) {kind=data data=B3/errors-of-messages}

**Các con số từ đâu ra.** Năm 2016, Traverse và Ochman đọc các lời nhắn của hai vi khuẩn và đếm các chữ sai [@traverse2016]. Mẹo là đọc mỗi lời nhắn nhiều lần. Một lỗi của máy đọc thì không lặp lại, còn một lỗi trong lời nhắn thì có. Một trong hai vi khuẩn là *E. coli*. Vi khuẩn kia là *Buchnera aphidicola*, nó sống bên trong rệp cây và có một bộ gen bé tí.

| Vi khuẩn | Chữ sai trong một triệu | Hơn kém |
| --- | ---: | ---: |
| *E. coli* | 46,3 | 3,4 |
| *Buchnera aphidicola* | 26,9 | 7,3 |

**Việc của bạn.**

1. **Một lời nhắn.** Lời nhắn của insulin có 465 chữ sau khi bị cắt như ở Chương 7. Một cỗ máy của *E. coli* làm ra nó. Tỉ lệ lời nhắn lành lặn là bao nhiêu? Dùng $(1 - e)^N$.
2. **Một cái bảng.** Tính tỉ lệ ấy cho 300; 1000; 3000 và 10 000 chữ, với cả hai vi khuẩn.
3. **Vẽ.** Đặt các tỉ lệ theo độ dài, mỗi vi khuẩn một đường cong.
4. **Đọc câu trả lời.** Đường cong của *E. coli* cắt mức 50 phần trăm ở độ dài nào?
5. **Độ không đảm bảo.** Tính lại cho 10 000 chữ với $46{,}3 + 3{,}4$ và với $46{,}3 - 3{,}4$. Làm như thế với vi khuẩn kia. Hai khoảng có chạm nhau không?
6. **Một con số cũ.** Trước khi có những lần đếm như thế, người ta thường dùng một lỗi trong 10 000 chữ [@milo2015errors]. Khi ấy tỉ lệ lời nhắn lành lặn trong các lời nhắn 10 000 chữ là bao nhiêu?
:::

## Hãy so sánh {#sec:trx-data-compare}

::: figure fig:trx-data-errors {fig=b3-06-data-errors-of-messages width=1}
Tỉ lệ lời nhắn lành lặn theo độ dài, tính từ hai tỉ lệ lỗi đã đo. Các dải nhạt cho thấy độ không đảm bảo làm gì.
:::

*Bước 1.* $(1 - 4{,}63 \times 10^{-5})^{465} = 0{,}979$. Vậy 97,9 phần trăm lành lặn.

*Bước 2.*

| Số chữ | *E. coli* / % | *Buchnera* / % |
| ---: | ---: | ---: |
| 300 | 98,6 | 99,2 |
| 1000 | 95,5 | 97,3 |
| 3000 | 87,0 | 92,2 |
| 10 000 | 62,9 | 76,4 |

*Bước 4.* Ở khoảng 15 000 chữ. Với vi khuẩn kia là khoảng 26 000. Ít có lời nhắn nào dài như vậy.

*Bước 5.* Với *E. coli*, khoảng đi từ 61 đến 65 phần trăm, với vi khuẩn kia từ 71 đến 82. Chúng không chạm nhau. Nhưng bề rộng ấy là một sai số chuẩn ở mỗi phía, và đó là một hàng rào hẹp. Các tác giả nói rằng không chắc hai bên khác nhau. Với một hàng rào rộng gấp đôi, hai khoảng chồng lên nhau một chút, ở gần 66 phần trăm.

*Bước 6.* 37 phần trăm. Con số cũ lớn gấp đôi con số mới, và ở độ dài này điều đó tạo ra khác biệt lớn.

## Điều mà các con số này không làm được {#sec:trx-data-limits}

Phép đếm gồm cả tổn thương. Một chữ của lời nhắn có thể thay đổi *sau khi* nó được đặt vào, và trong phép đếm thì trông như nhau. Vậy bản thân cỗ máy có thể tốt hơn 46 trong một triệu một chút.

Và phép tính coi mọi chữ như nhau. Thật ra một số thay đổi hay gặp hơn những thay đổi khác. Với tỉ lệ lời nhắn lành lặn thì điều này hầu như không quan trọng, chừng nào trung bình còn đúng.

Cuối cùng, "không lành lặn" không phải là "vô dụng". Nhiều chữ sai không thay đổi gì trong protein, như Chương 8 sẽ cho thấy.
