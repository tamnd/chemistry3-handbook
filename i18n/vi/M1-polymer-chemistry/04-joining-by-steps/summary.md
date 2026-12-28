---
title: Tóm tắt
source: content/M1-polymer-chemistry/04-joining-by-steps/summary.md
source_hash: 3ae5981a
translator: agent:vi-2026-12
reviewed_by: ""
---

Ba điều giữ cho một mạch ngắn: những đầu chưa phản ứng, những đầu không có bạn, và nước quay trở lại. @fig:stg-summary-three-limits đặt chúng lên cùng một thang.

::: figure fig:stg-summary-three-limits {fig=m1-04-summary-three-limits width=1}
Đầu tự do của ba phản ứng khi thời gian trôi đi. Phản ứng thứ nhất đi tiếp không có giới hạn. Phản ứng thứ hai dừng ở chỗ lệch của nó, và phản ứng thứ ba dừng ở lượng nước của nó. Tính với những con số chọn riêng cho hình.
:::

1. Một phân tử có hai đầu nối được thì sau mỗi bước vẫn còn nối được (@sec:stg-one-end-or-two).
2. Khi polymer hoá từng bước, hai mẩu bất kì nối được với nhau, dù dài bao nhiêu (@def:stg-step-growth).
3. Mỗi liên kết nối làm hai phân tử thành một. Vậy độ dài trung bình là số đơn vị chia cho hiệu của số đơn vị và số liên kết nối (@der:stg-count-the-molecules).
4. Độ dài trung bình tuỳ vào các đầu *còn lại*. Còn một nửa số đầu tự do nghĩa là dài gấp đôi.
5. Các phân tử đơn lẻ hết sớm. Các mạch dài đến từ những liên kết nối cuối cùng.
6. Khi hai loại đầu gặp nhau như trong một phản ứng bậc hai, độ dài trung bình lớn lên theo một đường thẳng theo thời gian (@der:stg-second-order).
7. Thừa một loại đầu thì có một cái trần. Khi ấy các mạch có cùng một loại đầu ở cả hai phía (@der:stg-balance).
8. Số mạch cho mỗi đơn vị thì cộng được: phần do các đầu tự do và phần do chỗ lệch, @eq:stg-add.
9. Một vị khách có một đầu cố ý đặt ra độ dài: có bao nhiêu khách thì có bấy nhiêu mạch.
10. Trong một bình kín, độ dài trung bình là $1 + \sqrt K$. Muốn có mạch dài thì nước phải đi, gần đến vết cuối cùng.
11. Nước trong nhựa nóng chảy mở các liên kết nối. Một chất dẻo ẩm mất độ dài chứ không mất khối lượng.
12. Phân tử nhỏ cũng có thể là một diol. Khi nó được bơm đi, một sự cân đối sai tự sửa lấy mình.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------------ | ------------ | ------------------------------ |
| $X_\mathrm{n} = 1/(1-p)$ | @eq:stg-carothers | mỗi phân tử có hai đầu, hai loại đầu bằng nhau, không có vòng |
| $(1-p)^2$ phân tử đơn lẻ | @eq:stg-free-monomer | hai đầu phản ứng mà không biết gì về nhau |
| $X_\mathrm{n} = 1 + kc_0t$ | @eq:stg-line | một $k$ cho mọi độ dài, và phân tử nhỏ rời đi ngay |
| $X_\mathrm{n} = \dfrac{1+s}{1+s-2sp}$ | @eq:stg-balance | $p$ đếm các đầu của loại thiếu |
| $1/X_\mathrm{n} \approx (1-p) + \tfrac12(1-s)$ | @eq:stg-add | cả hai phần đều nhỏ |
| $X_\mathrm{n} = (N_0+N')/N'$ | @eq:stg-stopper | phản ứng đã đi đến cùng |
| $X_\mathrm{n} = 1 + \sqrt K$ | @eq:stg-closed-length | bình kín, lúc đầu không có nước |
| $w = K/[X_\mathrm{n}(X_\mathrm{n}-1)]$ | @eq:stg-water-left | ở cân bằng, $w$ tính cho mỗi đơn vị |

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị đo | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $p$ | độ chuyển hoá: phần các đầu đã phản ứng | @sec:stg-each-link |
| $N_0$, $N$ | số đơn vị; số phân tử bây giờ | @sec:stg-each-link |
| $X_\mathrm{n}$ | số đơn vị trung bình của một mạch | @sec:stg-each-link |
| $M_0$ | khối lượng mol trung bình của một đơn vị, g/mol | @sec:stg-four-numbers |
| $c$, $c_0$ | nồng độ của một loại đầu, bây giờ và lúc đầu, mol/L | @sec:stg-tail |
| $s$ | độ cân đối: số đầu của loại thiếu chia cho số đầu của loại kia | @sec:stg-left-over |
| $N'$ | số vị khách có một đầu | @sec:stg-stopper |
| $K$ | hằng số cân bằng của một liên kết nối | @sec:stg-closed-vessel |
| $w$ | lượng nước còn lại, số phân tử cho mỗi đơn vị | @sec:stg-how-little |

## Những con số nên nhớ

| Cái gì | Con số |
| -------------------------------------------- | ------------ |
| 90; 95; 99; 99,5 phần trăm | 10; 20; 100; 200 đơn vị |
| thừa một phần trăm của một loại đầu | nhiều nhất 199 đơn vị |
| bình kín với $K = 4$ | 3 đơn vị |
| nước được phép còn cho 100 đơn vị với $K = 4$ | 1 phần 2500 |
| khối lượng của một đơn vị, nylon 6,6 và PET | 113 và 96 g/mol |
| PEF, năm giờ ở 205 °C | từ 57 lên 144 đơn vị |

## Gấp sách lại

1. Hãy suy ra phương trình Carothers bằng 100 que diêm và không dùng công thức nào.
2. Vì sao bạn không thể làm sạch một polymer khỏi những đầu chưa phản ứng?
3. Một mạch có amine ở cả hai đầu. Điều này nói gì với bạn về công thức pha trộn?
4. Vì sao một nhà máy làm polyester có một cái bơm, mà một nhà máy làm muối thì không?
5. Bạn sẽ làm phép đo nào để biết độ dài trung bình của một mẫu mà không phải cân một phân tử nào?
