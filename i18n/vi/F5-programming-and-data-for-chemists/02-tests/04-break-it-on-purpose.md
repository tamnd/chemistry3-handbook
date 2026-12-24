---
title: Cố ý làm hỏng
source: content/F5-programming-and-data-for-chemists/02-tests/04-break-it-on-purpose.md
source_hash: 790034e4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chuông báo khói treo trên trần nhà, và ba năm nay nó im lặng. Là vì không có khói, hay vì hết pin? Bạn không nghe ra sự khác nhau. Vì thế chuông có một cái nút, và mỗi tháng một lần có người bấm vào đó.

Một bộ kiểm thử lúc nào cũng có đèn xanh gặp đúng vấn đề ấy. Là không có lỗi, hay các bài kiểm thử không thấy lỗi? Bộ kiểm thử cũng cần một cái nút.

## Cài một lỗi {#sec:tst-plant}

Cái nút ấy là một lỗi do chính bạn đặt vào. Bạn lấy một chương trình mà bạn tin, đổi một dấu, rồi chạy các bài kiểm thử. Nếu có đèn đỏ thì bộ kiểm thử thấy được lỗi này. Nếu tất cả vẫn xanh thì bạn vừa biết thêm một điều về bộ kiểm thử của mình. Sau đó bạn trả dấu ấy về như cũ.

::: figure fig:tst-plant {fig=f5-02-plant-a-bug width=1 interactive=plant-a-bug}
Đi bốn bước là hết một vòng, và bạn trở lại với một chương trình tốt. Trên trang web, bạn chọn một trong các lỗi và xem bài kiểm thử nào nhận ra nó.
:::

Hãy làm một vòng. Trong hàm đọc số có dòng `n = 10*n + digit`. Giả sử ngón tay gõ trượt, và chỗ số 10 thành số 9. Điều gì sẽ xảy ra với `CH3COOH`? Không có gì, vì mỗi con số trong đó chỉ có một chữ số, và 9 nhân 0 cũng là 0. Trong công thức của đường, số 12 thành $9 \times 1 + 2 = 11$. Số 22 thành 20, và số 11 thành 10. Vậy đèn của đường phải đỏ, còn các đèn khác thì không. Chúng tôi đã chạy thử:

```text
--- FAIL: TestAtoms
    parser_test.go:35: C12H22O11: got map[C:11 H:20 O:10] and <nil>, want map[C:12 H:22 O:11]
```

Bạn đã nói trước đèn nào sẽ đỏ, và đúng là đèn ấy. Điều đó đáng giá hơn nhiều so với "tất cả đều xanh". Bây giờ bạn biết rằng đèn của đường có nối với một cái gì đó.

## Lỗi sống sót {#sec:tst-survivor}

Không phải lỗi nào cũng bị bắt. Chữ số là một kí tự nằm giữa `'0'` và `'9'`, và chương trình hỏi `r <= '9'`. Bỏ dấu bằng đi thì còn `r < '9'`. Khi ấy 9 không còn là chữ số nữa. Đây là lỗi lệch một của @sec:hlo-slip, mặc áo mới.

Cả sáu bài kiểm thử đã chọn đều có đèn xanh. Hãy nhìn lại chúng: `C12H22O11`, `Ca(OH)2`, `CH3COOH`, `CuSO4·5H2O`, `Water`, `Ca(OH2`. Không bài nào có số 9.

::: figure fig:tst-survives {fig=f5-02-bug-that-survives width=1}
Một dấu bị đổi mà không ai nhận ra, và bài kiểm thử còn thiếu. Công thức này là của paracetamol, và công thức nào có số 9 cũng dùng được.
:::

Một lỗi cài vào mà không đèn nào báo là một món quà. Nó nói đúng bài kiểm thử nào bạn đã quên. Ở đây đó là một công thức có số 9 (@fig:tst-survives). Quy tắc 2 của @alg:tst-choose đã đòi các biên, và chữ số có hai biên: 0 và 9. Chúng ta đã đọc lướt qua.

## Một bộ kiểm thử đáng giá bao nhiêu? {#sec:tst-worth}

Bây giờ hãy làm việc này với nhiều lỗi, hết lỗi này đến lỗi khác, và đếm. Chúng tôi đi qua bộ phân tích cú pháp ngắn, chừng một trăm dòng, và tạo ra 24 thay đổi nhỏ: đổi một dấu, thêm hoặc bớt 1, bỏ đi một con số. Sau mỗi thay đổi, chương trình chạy bốn bộ kiểm thử và ghi lại có đèn nào đỏ không:

```text
$ go run ./F5/cmd/02-plant
```

Bốn dòng cuối của kết quả in ra là:

```text
water only          1 tests,  6 of 24 changes caught
ten of a kind      10 tests,  6 of 24 changes caught
six chosen          6 tests, 16 of 24 changes caught
six and six edges  11 tests, 23 of 24 changes caught
```

Bốn bộ ấy lần lượt là: chỉ có nước; mười bài cùng một kiểu; sáu bài được chọn; sáu bài ấy cộng thêm các biên. Mỗi dòng cho biết bộ kiểm thử có bao nhiêu bài và bắt được bao nhiêu trong 24 thay đổi. Bộ thứ hai có mười công thức, và chúng đều giống nước: `CO2`, `NH3`, `CH4`, `N2`, `O2`, `SO2`, `SO3`, `N2O`, `H2O2` và chính `H2O`. Mười bài bắt được đúng những gì một bài bắt được. Chín bài kia không thấy thêm một lỗi nào.

::: figure fig:tst-worth {fig=f5-02-worth-of-a-test-set width=1}
Vẫn 24 lỗi cài vào ấy, đem thử với bốn bộ kiểm thử. Bộ cuối có thêm năm bài ở các biên, và nó còn xem kĩ một thông báo.
:::

Để có bộ cuối, chúng tôi đi từ lỗi sống sót này sang lỗi sống sót khác, và mỗi lần hỏi còn thiếu đầu vào nào. `NaCl` có một kí hiệu hai chữ cái ở cuối dòng chữ. `C8H9NO2` có số 9. `Na2SO4*10H2O` có dấu sao thay cho dấu chấm, và có chữ số 0 trong một con số. Thêm hai đầu vào sai: một dấu ngoặc đóng mà chưa từng mở, và một dòng chữ trống. Và bài kiểm thử cho `Water` bây giờ xem cả thông báo, kể cả vị trí ghi trong đó.

Có một thay đổi lọt qua tất cả. Nó viết `r < 'z'` ở chỗ của `r <= 'z'`. Muốn thấy nó, bạn cần một kí hiệu có chữ cái thứ hai là z, mà không nguyên tố nào có kí hiệu như thế. Quy tắc đã hỏng, và không công thức nào trên đời cho thấy điều đó. Có những thay đổi như vậy, và bạn phải xem từng cái một. Vì thế đừng chờ đợi 24 trên 24.

Cũng đừng mang con số 16 trên 24 đi theo. Chính chúng tôi chọn 24 thay đổi ấy. Chọn những thay đổi khác thì số đếm sẽ khác. Cái còn lại là thứ tự của bốn thanh, và con đường đi đến một bộ tốt hơn: cài lỗi, nhìn, thêm một bài.

::: misconception mis:tst-all-passed (Mọi bài kiểm thử đều qua, vậy không có lỗi)
*Ý nghĩ:* chương trình có một trăm bài kiểm thử, và tất cả đều xanh. Vậy nó không có lỗi. Và hai trăm bài thì tốt gấp đôi.

*Sự thật:* bài kiểm thử chỉ cho thấy những lỗi mà nó thấy được (@law:tst-green-is-weak). Một trăm bài cùng một kiểu là một bài, hỏi một trăm lần (@fig:tst-more). Ở @sec:tst-worth, mười bài như thế không bắt được nhiều hơn một bài. Hãy hỏi các bài kiểm thử của bạn đã bắt được những lỗi nào, lỗi cài vào hay lỗi thật cũng được. Nếu câu trả lời là "chưa lỗi nào", hãy bấm nút.

Chúng tôi đã tìm một nghiên cứu đếm xem bao nhiêu người có ý nghĩ này, và không tìm thấy.
:::

::: figure fig:tst-more {fig=f5-02-error-more-tests width=1}
Nhiều bài kiểm thử hơn, hay chọn bài khéo hơn? Mỗi vòng tròn là một lỗi cài vào. Vòng tô kín là lỗi đã bị bắt. Ở vòng rỗng, mọi đèn vẫn xanh.
:::

Có những nhóm đi xa hơn và viết bài kiểm thử trước. Họ viết nó, chạy nó và thấy đèn đỏ, vì chương trình chưa có. Rồi họ viết chương trình cho đến khi đèn xanh. Nhờ thế mỗi bài đã từng đỏ một lần. Bạn không cần ngày nào cũng làm như vậy. Nhưng với mỗi bài kiểm thử, hãy thấy nó đỏ một lần.

::: figure fig:tst-check-survivor {fig=f5-02-check-survivor width=1}
Hình cho phần tự kiểm tra: chương trình không còn nhận dấu sao thay cho dấu chấm, và mọi đèn vẫn xanh.
:::

::: check chk:break-it-on-purpose
1. Trong bốn bài mới ở @fig:tst-check-survivor, bài nào làm lộ lỗi đã cài? Khi ấy chương trình sẽ nói gì?
2. Ai đó cài `9*n` thay cho `10*n`, và các bài kiểm thử của bạn vẫn xanh. Còn thiếu loại công thức nào?
3. Có hai bộ kiểm thử: A có 40 bài và bắt được 7 trong 24 lỗi, B có 8 bài và bắt được 19. Bạn lấy bộ nào, và làm gì tiếp?
4. Sau một buổi tối cài lỗi, bạn đi ngủ. Trước đó bạn phải làm gì?
:::
