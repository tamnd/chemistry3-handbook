---
title: Các bậc của ion
source: content/P5-molecular-spectroscopy/11-knocking-electrons-out/06-steps-of-the-ion.md
source_hash: 99aa1d70
translator: agent:vi-2026-12
reviewed_by: ""
---

*Một bài thực hành với dữ liệu.* Bạn cần trang này, một cây bút chì, giấy kẻ ô và một máy tính bỏ túi, và khoảng 50 phút. **Chưa có người nào làm thử.**

**Câu hỏi.** Các dải của nitơ trong chương này được tính từ một bảng hằng số của ion. Bạn có tự làm được việc này không? Và bạn có kiểm tra được kết quả bằng một thứ ánh sáng mà không ai làm ra vì mục đích ấy không?

::: lab lab:pes-steps-of-the-ion (Các bậc của ion) {kind=data data=nitrogen-ion}

Bảng này có ion $\ce{N2+}$ ở ba trạng thái [@huberherzberg2026]. Con số đầu tiên là khoảng cách từ dao động thấp nhất của trạng thái thứ nhất đến dao động thấp nhất của trạng thái trong hàng. Chúng tôi tính nó từ các hằng số của nguồn. Ba con số đầu trong một hàng là số sóng tính bằng cm⁻¹.

| Trạng thái của ion | vạch đầu tiên cao hơn | $\tilde\omega_\mathrm{e}$ | $\tilde\omega_\mathrm{e}x_\mathrm{e}$ | độ dài, pm |
| ------ | -------- | -------- | ------ | ------ |
| X | 0 | 2207,0 | 16,10 | 111,64 |
| A | 9015,6 | 1903,7 | 15,02 | 117,49 |
| B | 25 566,1 | 2419,8 | 23,19 | 107,42 |

Phân tử có 2358,6 và 14,32 cm⁻¹, và độ dài 109,77 pm. Electron đầu tiên của nó tốn 15,581 eV, và cái giá này dẫn đến vạch đầu tiên của X. Còn 8065,5 cm⁻¹ là 1 eV.

1. *Trước hết hãy ước đoán.* Chỉ nhìn các độ dài. Dải nào sẽ là một dãy dài? Trong dải nào các bậc sẽ lớn hơn trong phân tử?
2. *Các bậc.* Trạng thái có $v$ bậc nằm cao hơn vạch đầu tiên một khoảng
$$ \tilde\omega_\mathrm{e}\,v - \tilde\omega_\mathrm{e}x_\mathrm{e}\,v(v+1). $$ {#eq:pes-steps}
Hãy tính biểu thức này cho $v$ = 1, 2 và 3 ở trạng thái X. Rồi làm như vậy cho A và B.
3. *Các vị trí.* Cộng con số của cột đầu tiên, chia cho 8065,5 rồi cộng 15,581. Bạn được mười hai vị trí tính bằng eV. Hãy viết chúng với ba chữ số sau dấu phẩy.
4. *Vẽ.* Lấy một trục từ 15 đến 20 eV, 3 cm cho 1 eV, và vẽ một vạch ở mỗi vị trí. Về độ cao, hãy dùng @eq:pes-simple-sum với $\bar v$ = 0,08; 1,32 và 0,14, hoặc cho mọi vạch cao bằng nhau.
5. *Các công việc.* So bậc đầu tiên của mỗi dải với bậc đầu tiên của phân tử. Viết cạnh mỗi dải xem electron của nó đã làm gì.
6. *Một phép kiểm tra từ bầu trời.* Một ion ở trạng thái B có thể rơi xuống trạng thái X và cho đi phần chênh lệch dưới dạng ánh sáng. Lấy vạch đầu tiên của B và vạch *thứ hai* của X. Ánh sáng này có bước sóng bao nhiêu? Hãy dùng 1239,84 eV nm.

:::

::: figure fig:pes-data-lines {fig=p5-11-data-lines-of-n2-plus width=1}
Mười hai vạch của bài thực hành với các bậc của chúng. Mọi vị trí được tính từ các hằng số của nguồn [@huberherzberg2026].
:::

## So sánh {#sec:pes-steps-compare}

*Các vị trí,* tính bằng eV:

| $v$ | X | A | B |
| ------ | -------- | -------- | -------- |
| 0 | 15,581 | 16,699 | 18,751 |
| 1 | 15,851 | 16,931 | 19,045 |
| 2 | 16,116 | 17,160 | 19,334 |
| 3 | 16,378 | 17,385 | 19,616 |

Chữ số cuối của bạn có thể lệch một đơn vị.

*Các bậc* là 270, 232 và 294 meV ở đầu dãy, và 262, 225 và 282 meV giữa vạch thứ ba và vạch thứ tư. Vậy chúng nhỏ dần, như trong mọi liên kết thật. Phân tử có 289 meV.

*Các công việc.* Trạng thái X có lò xo mềm hơn một chút: một electron liên kết yếu đã ra đi. Trạng thái A có lò xo mềm hơn nhiều: một electron liên kết đã ra đi. Trạng thái B có lò xo cứng hơn của phân tử một chút: electron ấy đã chống lại liên kết.

*Phép kiểm tra từ bầu trời.* Hiệu là $18{,}751 - 15{,}851 = 2{,}900$ eV, và đó là ánh sáng 427,5 nm. Nitơ và ion của nó phát sáng trong cực quang, thứ ánh sáng ở miền cực bắc và cực nam, và vạch xanh lam mạnh nhất ở đó nằm ở 428 nm [@wikipediaaurora2026]. Không phòng thí nghiệm nào làm ra ánh sáng này. Các hạt từ vũ trụ đập vào không khí, và ion cho cùng một hiệu số.

## Phép tính đơn giản tốt đến đâu? {#sec:pes-how-good}

Đây là các phần của dải thứ hai, tính theo hai cách. Hàng thứ hai dùng hai lò xo không bằng nhau có các bậc nhỏ dần, và chúng tôi giải nó bằng máy tính.

| Vạch | 1 | 2 | 3 | 4 | 5 | 6 |
| ------------------------ | ---- | ---- | ---- | ---- | ---- | ---- |
| phép tính đơn giản, % | 27 | 35 | 23 | 10 | 3 | 1 |
| hai thung lũng không bằng nhau, % | 26 | 32 | 22 | 12 | 5 | 2 |

Phép tính đơn giản cho đúng hình dạng của dãy, và lệch vài phần trăm ở một số vạch. Nó đặt quá ít vào đầu xa, vì thung lũng của ion mềm hơn ở phía liên kết dài.

**Bài thực hành này không cho thấy điều gì.** Bạn đã tính các vị trí từ các hằng số, mà các hằng số ấy thì người khác đã tìm ra từ ánh sáng. Vì vậy việc chúng hợp với phổ vẽ trong chương này không có gì lạ: phổ ấy được vẽ từ cùng một bảng. Phép kiểm tra độc lập duy nhất ở đây là ánh sáng 428 nm. Các độ cao chưa được so với phép đo nào. Trong một phổ đo thật, chúng còn phụ thuộc một chút vào màu của ngọn đèn.

## Thay đổi một điều {#sec:pes-steps-change}

- *Người anh em sinh đôi nặng hơn.* Nitơ có hai nguyên tử khối lượng 15 thì có khối lượng rút gọn lớn gấp 1,071 lần. Chuyện gì xảy ra với các bậc, và với các độ dài?
- *Chỉ một vạch.* Có người cho bạn vạch đầu tiên của mỗi dải và không cho vạch thứ hai. Những câu trả lời nào của bạn ở bước 5 vẫn còn đưa ra được?
