---
title: Khả năng của x
source: content/M1-polymer-chemistry/05-the-flory-distribution/02-the-chance-of-x.md
source_hash: fcbcc063
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ ta thay các chữ số bằng một phương trình. Nó có hai phần và không có phép cộng nào.

## Các liên kết nối, và một cái đầu {#sec:flr-links-and-one-end}

Điều gì phải xảy ra để có một mạch năm đơn vị? Đơn vị thứ nhất phải có liên kết nối sang đơn vị thứ hai. Đơn vị thứ hai cần một liên kết nối sang đơn vị thứ ba, và cứ thế. Tất cả là bốn liên kết nối. Rồi đơn vị thứ năm phải không có liên kết nối nào nữa.

::: figure fig:flr-each-link-one-throw {fig=m1-05-each-link-one-throw width=1}
Một mạch năm đơn vị. Bốn lần câu trả lời là có, mỗi lần với khả năng $p$. Một lần nó là không, với khả năng $1 - p$.
:::

Năm câu trả lời không biết về nhau. Vậy ta nhân các khả năng của chúng, như khi tung đồng xu nhiều lần liền (@der:tru-signs).

::: derivation der:flr-chance-of-x (Phần các mạch có x đơn vị) {lean="none: tích của các khả năng độc lập"}
*Bắt đầu.* Lấy một mạch bất kì và đứng ở đơn vị đầu tiên của nó. Khả năng có liên kết nối sang đơn vị tiếp theo là $p$, lần nào cũng thế.

*Liên kết nối.* Một mạch có $x$ đơn vị thì có $x - 1$ liên kết nối. Khả năng để tất cả chúng đều có mặt là $p^{x-1}$.

*Đầu mạch.* Đơn vị mang số $x$ phải không có liên kết nối sang đơn vị tiếp theo. Khả năng ấy là $1 - p$.

*Gộp lại.* Phần các mạch có $x$ đơn vị là
$$ N_x = p^{\,x-1}(1-p). $$ {#eq:flr-number}

*Thử.* Với $x = 1$ ta được $1 - p$. Đúng thế: đơn vị đầu tiên cũng là đơn vị cuối cùng.
:::

Hãy thử với các chữ số. Khi $p = 0{,}9$, phần các mạch có 8 đơn vị là $0{,}9^7\times0{,}1 = 0{,}048$. Trong 96 mạch của ta, đó là 4,6 mạch. Ta đã thấy 5.

::: example ex:flr-half (Một nửa số đầu)
Khi $p = 0{,}5$, các phần là 0,5; 0,25; 0,125 và 0,0625 cho 1, 2, 3 và 4 đơn vị.

*Thử.* Cộng lại, bốn phần ấy là 0,9375. Phần còn lại, một mạch trong 16, dài hơn bốn đơn vị. Đó là $0{,}5^4$: một mạch như thế phải có ít nhất bốn liên kết nối.
:::

Dòng cuối của ví dụ đáng giữ lại. Một mạch dài hơn $x$ đơn vị khi $x$ liên kết nối đầu tiên của nó đều có mặt. Vậy phần của tất cả các mạch dài hơn $x$ là
$$ N_{>x} = p^{\,x}. $$ {#eq:flr-longer}

## Mọi độ dài, và độ dài một nhiều nhất {#sec:flr-every-length}

@fig:flr-number-share-three-conversions vẽ @eq:flr-number với ba độ chuyển hoá. Bạn đã viết gì trong phần dự đoán?

::: figure fig:flr-number-share-three-conversions {fig=m1-05-number-share-three-conversions width=1}
Phần các mạch có $x$ đơn vị, với 90; 98 và 99,5 phần trăm. Các chấm bên trái nằm ở một đơn vị. Kết quả tính.
:::

Cả ba đường cong đều cao nhất ở đầu bên trái, tại $x = 1$. Mỗi bước sang phải nhân phần ấy với $p$, và $p$ nhỏ hơn 1. Vậy các phần giảm và không bao giờ tăng. *Mạch dễ gặp nhất là một đơn vị đơn lẻ, ở mọi độ chuyển hoá.*

Đó là câu trả lời C, và nó nghe như sai. Vậy mẻ ở 98 phần trăm đầy monomer sao? Không. Đơn vị đơn lẻ là *độ dài* hay gặp nhất, nhưng chỉ 2 trong 100 mạch có độ dài ấy. 98 mạch kia chia nhau các độ dài từ 2 đến vài trăm, và mỗi độ dài này đều hiếm hơn một chút.

::: example ex:flr-monomer-at-98 (Còn lại bao nhiêu monomer?)
Khi $p = 0{,}98$, phần các mạch có một đơn vị là $1 - p = 0{,}02$. Vậy 2 trong 100 phân tử là monomer.

*Tính theo khối lượng.* 100 mạch có 5000 đơn vị, vì trung bình là 50. Hai trong số các đơn vị ấy đứng đơn lẻ. Đó là $2/5000 = 0{,}0004$, tức 0,04 phần trăm khối lượng.

*So sánh.* @eq:stg-free-monomer nói $(1-p)^2$, và đó cũng là con số này.
:::

## Mỗi độ chuyển hoá một đường thẳng {#sec:flr-line-on-a-log-axis}

Bằng mắt thì khó đánh giá một đường cong. Đây là một đường cong của @eq:flr-number hay là một đường khác cũng đi xuống? Hãy lấy logarit của cả hai vế:
$$ \log N_x = \log(1-p) + (x-1)\log p. $$ {#eq:flr-log-line}

Đó là một đường thẳng theo $x$. Độ dốc là $\log p$, một số âm nhỏ.

::: figure fig:flr-straight-on-a-log-axis {fig=m1-05-straight-on-a-log-axis width=1}
Vẫn các phần ấy trên một thang đi theo hệ số mười. Mỗi độ chuyển hoá cho một đường thẳng. Mạch càng dài thì đường càng thoải. Kết quả tính.
:::

Có một cách nhanh để đọc một đường như thế. Hãy hỏi phải đi sang phải bao xa thì phần ấy nhỏ đi mười lần. Câu trả lời là $-1/\log_{10}p$ đơn vị. Với $p = 0{,}9$ đó là 22 đơn vị, với 0,98 là 114 và với 0,995 là 459. Lần nào nó cũng bằng khoảng 2,3 lần độ dài trung bình.

Một polymer dây chuyền của Chương 7 cũng thường cho một đường như thế. Ở đó $p$ có ý nghĩa khác. Nó là khả năng để một đầu đang lớn lên gắn thêm một đơn vị nữa trước khi có gì chặn nó lại. Câu hỏi ở mỗi đơn vị thì vẫn thế: đi tiếp, hay dừng?

| Số đơn vị $x$ | A | B | C |
| --- | --- | --- | --- |
| 1 | 0,100 | 0,100 | 0,020 |
| 2 | 0,090 | 0,050 | 0,020 |
| 3 | 0,081 | 0,033 | 0,020 |
| 4 | 0,073 | 0,025 | 0,020 |

Table: Phần của các mạch trong ba đám đông, cho phần tự kiểm tra bên dưới.

::: check chk:flr-the-chance-of-x
1. Đám đông nào trong các đám A, B và C của bảng theo @eq:flr-number? $p$ của nó là bao nhiêu?
2. Ở độ chuyển hoá nào thì một nửa số phân tử có đúng một đơn vị?
3. Khi $p = 0{,}99$, phần nào của các mạch dài hơn 100 đơn vị? Đừng cộng gì cả.
4. Phần các mạch có 30 đơn vị bằng một phần mười phần các mạch có 7 đơn vị. $p$ là bao nhiêu?
:::
