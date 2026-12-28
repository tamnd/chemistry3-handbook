---
title: Cắt ở mỗi số chín
source: content/M1-polymer-chemistry/05-the-flory-distribution/01-cut-at-each-nine.md
source_hash: 0ef0c9c7
translator: agent:vi-2026-12
reviewed_by: ""
---

Trước khi tính bất cứ thứ gì, ta làm ra các mạch. Không cần bình. Một hàng chữ số ngẫu nhiên là đủ.

## Một mạch từ các chữ số {#sec:flr-chain-from-digits}

Hãy đi dọc một mạch, từ đầu này đến đầu kia. Ở mỗi đơn vị bạn hỏi: có liên kết nối sang đơn vị tiếp theo không? Trong một mẻ có $p = 0{,}9$, câu trả lời là *có* chín lần trong mười. Khi là *không* thì mạch kết thúc ở đây.

Một chữ số ngẫu nhiên trả lời được câu hỏi này. Có mười chữ số, và khả năng gặp mỗi chữ số đều như nhau. Hãy để 0 đến 8 nghĩa là *có, đi tiếp*, và để 9 nghĩa là *không, đây là đơn vị cuối cùng*. Khi ấy mỗi chữ số là một đơn vị, và một mạch kết thúc sau mỗi số chín.

::: figure fig:flr-digits-cut-at-nine {fig=m1-05-digits-cut-at-nine width=1}
Sáu mươi chữ số ngẫu nhiên. Sau mỗi số 9 có một vạch. Các con số ở trên là độ dài của bảy mạch đã trọn vẹn.
:::

Mạch thứ nhất của @fig:flr-digits-cut-at-nine có 8 đơn vị, mạch thứ hai có 17 và mạch thứ ba có 7. Rồi đến hai mạch ngắn và một mạch chỉ có một đơn vị. Cứ thế đi tiếp vài hàng là bạn có một đám đông các mạch (@fig:flr-sample-of-forty-chains).

::: figure fig:flr-sample-of-forty-chains {fig=m1-05-sample-of-forty-chains width=1 interactive=chance-draws-lengths}
Bốn mươi mạch đầu tiên của vẫn những chữ số ấy, theo thứ tự mà chúng đến. Mỗi thanh là một mạch. Đường nét đứt là trung bình mà quy tắc hứa hẹn, 10 đơn vị. Mô phỏng. Hình động trên trang web tự bốc thăm các mạch của nó.
:::

Hãy nhìn hình một lúc. Không thanh nào đã bảo thanh tiếp theo phải dài bao nhiêu. Có những thanh một đơn vị đứng cạnh một thanh 39. Trung bình của bốn mươi mạch này là 9,25 đơn vị, còn quy tắc cho một hàng chữ số thật dài là 10.

Vì sao bức tranh này đúng cho một cái bình? Vì ta đã đặt cùng một giả thiết hai lần. Trong bình, một đầu phản ứng với khả năng $p$, và nó không biết mạch của mình dài bao nhiêu (@sec:stg-tail). Trong hàng chữ số, một đơn vị có liên kết nối với khả năng 0,9, và không chữ số nào biết những chữ số đứng trước nó.

## Từ một sợi đến một đường cong {#sec:flr-three-views}

Nhà hoá học có ba bức tranh về cùng một thứ (@fig:flr-three-views-of-chance). Trên bàn là một sợi hay một cục. Trong đầu là một đám đông các mạch có nhiều độ dài. Trên giấy là một đường cong: độ dài về bên phải, số mạch lên phía trên.

::: figure fig:flr-three-views-of-chance {fig=m1-05-three-views-of-chance width=1}
Một mẫu với ba cách nhìn: một sợi, các mạch của nó, và đường cong đếm các mạch ấy. Số mạch theo độ dài, tính với $p = 0{,}9$.
:::

Phần còn lại của chương nói về bức tranh thứ ba. Nhưng hãy trở về bức tranh thứ hai mỗi khi một công thức trông lạ lùng.

## Nhiều chữ số thì yên {#sec:flr-many-are-calm}

Một mạch có thể có bất kì độ dài nào. Không ai nói trước được. Hãy lấy mười mạch và nhìn trung bình của chúng. Trong các chữ số của ta, mười mạch đầu có trung bình 6,8, và một nhóm mười mạch khác có 19,0. Vẫn còn rất lung tung.

Bây giờ lấy tất cả 96 mạch của một trang có 1000 chữ số. Trung bình của chúng là 10,29. Với 100 000 chữ số nó còn gần 10 hơn nữa. Từng lần bốc thăm thì vẫn lung tung, còn đám đông thì yên lại (@fig:flr-calm-crowd).

::: figure fig:flr-calm-crowd {fig=m1-05-calm-crowd width=1}
Độ dài trung bình sau mỗi mạch mới, với ba hàng chữ số. Ở bên trái các đường nhảy lên nhảy xuống, và về bên phải chúng gặp nhau ở 10. Mô phỏng.
:::

Một cái bình thật thì yên đến mức nào? Một đám đông gồm $n$ biến cố ngẫu nhiên phân tán khoảng $\sqrt n$. Gam nylon ở đầu chương có $3{,}7\times10^{17}$ mạch 37 đơn vị. Căn bậc hai của số này là $6\times10^8$. Vậy số đếm có thể lệch $6\times10^8$ mạch. Nghe thì nhiều, nhưng đó chưa đến hai phần tỉ.

Còn thị trấn? Ở đó có 1250 người 37 tuổi, và căn bậc hai là 35. Như thế là 3 phần trăm. Thật ra sai số còn lớn hơn, vì tuổi của người trong một thị trấn không phải là chuyện của những lần bốc thăm độc lập. Cái bình thắng hai lần: nó có nhiều thành viên hơn, và chúng không biết về nhau.

::: figure fig:flr-check-count-from-digits {fig=m1-05-check-count-from-digits width=0.95}
Bốn mươi chữ số lấy từ một trang khác.
:::

::: check chk:flr-cut-at-each-nine
1. Cắt các chữ số của @fig:flr-check-count-from-digits sau mỗi số 9. Bạn được những độ dài nào? Trung bình của các mạch trọn vẹn là bao nhiêu?
2. Bạn muốn có các mạch cho độ chuyển hoá 80 phần trăm. Những chữ số nào kết thúc một mạch?
3. Mạch vừa rồi có 60 đơn vị. Điều này có làm thay đổi khả năng để mạch tiếp theo ngắn không?
4. Hai người bạn mỗi người bốc một mạch. Một mạch có 3 đơn vị, còn mạch kia có 41. Ai đã làm sai?
:::
