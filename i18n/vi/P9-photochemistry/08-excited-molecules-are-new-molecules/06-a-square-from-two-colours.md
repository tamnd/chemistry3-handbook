---
title: Một hình vuông từ hai màu
source: content/P9-photochemistry/08-excited-molecules-are-new-molecules/06-a-square-from-two-colours.md
source_hash: 5cb89359
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn đã đi quanh hình vuông một lần với 2-naphthol. Trong bài thực hành này, bạn đi quanh nó cho ba chất màu nữa, và một trong số đó sẽ không chịu theo. Rồi bạn hỏi câu thứ hai cho một acid quang trong năm chất lỏng.

::: lab lab:nap-square-from-two-colours (Mạnh trong ánh sáng, và có kịp không?) {kind=data data=acids-in-light}

Bạn cần giấy, một cây bút chì và một máy tính bỏ túi. Các con số là do người khác đo [@hurley2021; @sulzner2025]. Không cần chất màu nào và không cần đèn nào.

**Phần A. Hình vuông.** Mọi bước sóng tính bằng nm. Cột cuối có giá trị trong tài liệu. *Hãy che nó lại* cho đến khi bạn tới bước 4.

| Chất màu | acid nhận | acid phát sáng | base nhận | base phát sáng | p$K_\mathrm{a}$ | p$K_\mathrm{a}^*$, của bạn | p$K_\mathrm{a}^*$, tài liệu |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 7-hydroxycoumarin | 324 | 397 | 366 | 453 | 7,8 | ______ | 0,4 |
| pyranine | 400 | 418 | 450 | 510 | 7,2 | ______ | 0,4 |
| fluorescein | 453 | 515 | 490 | 515 | 6,4 | ______ | 6,3 |

1. *Dự đoán.* Chỉ nhìn các màu. Những chất màu nào trở thành acid mạnh hơn trong ánh sáng, và chất nào mạnh lên nhiều nhất?
2. *Tính các năng lượng.* Đổi mỗi bước sóng sang kJ/mol bằng $119\,627/\lambda$. Lấy trung bình của hai số cho acid và cho base.
3. *Đi vòng.* Tính p$K_\mathrm{a}^*$ bằng @eq:nap-forster.
4. *So sánh* với tài liệu. Với chất màu nào, hình vuông lệch xa? Hãy nhìn hai sự phát sáng của nó. Bạn nhận thấy gì?

**Phần B. Đồng hồ.** Acid quang B mất proton với $k_\mathrm{PT}$ = 3 × 10¹¹ s⁻¹ trong nước, 8 × 10⁹ trong methanol, 5 × 10⁹ trong ethanol, 1,25 × 10⁹ trong DMSO và 0,25 × 10⁹ trong acetone.

5. *Tính* bằng @eq:nap-in-time phần mất proton với một thời gian sống 1 ns, rồi với 10 ns.
6. *Vẽ* cả hai dãy theo $\log_{10}k_\mathrm{PT}$ trên một tờ giấy. Hai đồ thị cách nhau bao xa dọc theo trục?
7. *Quyết định.* Bạn muốn một chất màu cho thấy bằng màu của nó là có một ít acetone trong nước hay có một ít nước trong acetone. Bạn thích lấy một chất có thời gian sống ngắn hay dài? Hãy nêu một lí do từ các đồ thị của bạn.
:::

## Điều bạn phải tìm thấy {#sec:nap-what-you-should-find}

7-Hydroxycoumarin có hai trung bình 335,3 và 295,5 kJ/mol, và p$K_\mathrm{a}^*$ là 0,8. Pyranine có 292,6 và 250,2 kJ/mol, và −0,2. Tài liệu cho 0,4 với cả hai. Vậy ở đây hình vuông đúng đến khoảng nửa đơn vị, dù sự phát sáng của acid phải được đo trong ethanol, vì trong nước người ta hầu như không thấy nó.

Fluorescein ra 4,7, còn tài liệu có 6,3. Hình vuông sai một đơn vị rưỡi. Hai sự phát sáng có cùng bước sóng, 515 nm. Nếu acid và base phát ra cùng một ánh sáng, ta phải hỏi có phải chính một dạng đang phát sáng không. Các tác giả bàn về điều này. Các thí nghiệm cho đến nay nói rằng không phải, và trong sự hấp thụ, dạng acid của fluorescein có một dải thứ hai, ở 472 nm [@hurley2021]. Với dải này, hình vuông cho 5,6, gần hơn. *Một cực đại là một con số về một dải, còn hình vuông muốn một con số về một bậc.* Khi các dải của hai dạng có hình khác nhau, trung bình của hai cực đại dẫn bạn đi lạc.

Ở phần B, các phần với 1 ns là 1,00; 0,89; 0,83; 0,56 và 0,20, và với 10 ns là 1,00; 0,99; 0,98; 0,93 và 0,71. Hai đường cong có cùng hình dạng, và chúng cách nhau một luỹ thừa của mười dọc theo trục, vì chỉ tích $k_\mathrm{PT}\,\tau_0$ là đáng kể.

Với bước 7, thời gian sống ngắn là lựa chọn tốt hơn. Với 10 ns, phần ấy hầu như không đổi qua bốn trong năm chất lỏng. Với 1 ns, nó giảm từ 1,00 xuống 0,20, nên màu cho biết nhiều hơn. Một chất màu sống quá lâu thì quên mất chất lỏng quanh nó ra sao.
