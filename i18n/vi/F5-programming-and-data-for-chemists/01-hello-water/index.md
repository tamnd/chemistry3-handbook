---
title: Xin chào, nước
source: content/F5-programming-and-data-for-chemists/01-hello-water/index.md
source_hash: 310700e2
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:hlo-opening {fig=f5-01-opening-strip width=1}
Một công thức viết trên dải giấy, và một tờ giấy có một khe hở. Bạn kéo dải giấy và mỗi lần chỉ thấy một kí tự. Tờ giấy che không cho biết kí tự tiếp theo là gì.
:::

Trên giá có một cái lọ mang nhãn $\ce{Ca(OH)2}$. Bạn nhìn chưa đến một giây là biết cứ mỗi ion calcium (canxi) thì có hai nguyên tử hydrogen (hiđro). Bây giờ hãy viết cái nhãn ấy lên một dải giấy, mỗi ô một kí tự: `C`, `a`, `(`, `O`, `H`, `)`, `2`. Lấy một tờ giấy có khe nhỏ đặt lên trên, rồi kéo dải giấy từ từ sang trái. Đến một lúc nào đó, trong khe hiện ra chữ `H`. Có bao nhiêu H?

Bạn không trả lời được. Ít ra là chưa. Câu trả lời nằm cách đó hai ô, và nó thậm chí không đứng ngay cạnh chữ H. Giữa hai bên còn có một dấu ngoặc.

Chương trình máy tính đọc đúng như vậy. Nó không bao giờ có cả công thức trước mắt như bạn. Nó có bảy kí tự xếp thành hàng, lấy từng kí tự một, và chỉ biết những gì đã ghi lại dọc đường. Vậy làm sao nó tìm ra rằng H được tính hai lần?

::: figure fig:hlo-three-views {fig=f5-01-three-views-lime width=1}
Calcium hydroxide (canxi hiđroxit, tức vôi tôi) nhìn theo ba cách. Chất bột vẫn nằm trong lọ đậy kín. Dải giấy ở bên phải là tất cả những gì chương trình nhận được.
:::

Trong chương này, bạn viết một chương trình biến dòng chữ của công thức thành danh sách các nguyên tử, rồi biến danh sách ấy thành khối lượng mol. Nó bắt đầu bằng năm dòng về nước. Đến cuối chương, nó đọc được dấu ngoặc, ngoặc nằm trong ngoặc và nước trong tinh thể. Gặp một công thức sai, nó trả lời bằng một câu có ích. Bước nào chúng ta cũng làm bằng tay trước, với bút chì. Sau đó chúng ta xem bước ấy được nói ra sao trong Go, ngôn ngữ của cuốn sách này. Không có máy tính bạn vẫn theo được từ đầu đến cuối, vì mọi kết quả in ra đều có trên trang giấy. Có máy tính thì vui hơn.

## Mục tiêu

Sau chương này bạn có thể:

- viết, chạy và sửa một chương trình nhỏ, và nói trước nó sẽ in ra gì;
- biến một công thức thành danh sách nguyên tử, từng bước một, theo cách của chương trình;
- dùng một chồng danh sách để xử lí dấu ngoặc, kể cả ngoặc nằm trong ngoặc;
- nói vì sao kí tự và byte là hai thứ khác nhau;
- làm cho chương trình từ chối một đầu vào sai bằng một câu mà người đọc dùng được.

## Bạn đã sẵn sàng chưa?

Những câu hỏi này không cần chương trình nào, chỉ cần một ít hoá học.

1. Khối lượng mol của nước là bao nhiêu, nếu một mol nguyên tử hydrogen nặng 1,008 g và một mol nguyên tử oxygen (oxi) nặng 15,999 g?
2. Công thức $\ce{Al2(SO4)3}$ đếm bao nhiêu nguyên tử mỗi loại?
3. Dấu chấm trong $\ce{CuSO4.5H2O}$ nói điều gì, và không nói điều gì?
4. Vì sao `co` không phải là kí hiệu của một nguyên tố?

Đây là đáp án. Câu 1: $2 \times 1{,}008 + 15{,}999 = \qty{18.015}{g/mol}$ (@def:mol-molar-mass). Câu 2: 2 nhôm (aluminium), 3 lưu huỳnh (sulfur) và 12 oxygen, vì số 3 đếm mọi thứ trong ngoặc (@sec:sym-brackets). Câu 3: dấu chấm nói rằng mỗi đơn vị của muối có năm phân tử nước đi kèm. Nó không phải là dấu nhân (@sec:sal-dot). Câu 4: kí hiệu bắt đầu bằng chữ hoa, và nếu có chữ thứ hai thì đó là chữ thường (@def:sym-symbol).

## Dự đoán

Một chương trình đọc hai dòng chữ, `CO` và `Co`. Ở một dòng nó phải tìm ra hai nguyên tử, ở dòng kia chỉ một. Đó là dòng nào? Hãy viết ra quy tắc mà bạn sẽ dặn một người chưa từng nghe đến hoá học, và mỗi lần chỉ thấy một kí tự. Rồi so quy tắc của bạn với @sec:hlo-one-or-two.
