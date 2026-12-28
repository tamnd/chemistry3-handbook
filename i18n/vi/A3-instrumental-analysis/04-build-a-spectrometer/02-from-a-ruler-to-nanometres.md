---
title: Từ cây thước đến nanômét
source: content/A3-instrumental-analysis/04-build-a-spectrometer/02-from-a-ruler-to-nanometres.md
source_hash: 7a0cbf3b
translator: agent:vi-2026-12
reviewed_by: ""
---

## Cái hộp là một tam giác {#sec:grt-the-box}

Đây lại là cái hộp, nhìn từ trên xuống (@fig:grt-box). Bên trái là khe hở giữa hai miếng bìa, và bên cạnh nó là dải giấy có các vạch milimét. Bên phải là tấm phim, và sau tấm phim là máy ảnh của điện thoại.

::: figure fig:grt-box {fig=a3-04-box-from-above width=1}
Cái hộp nhìn từ trên xuống, đã bỏ nắp. Ánh sáng đến từ một ngọn đèn sau tờ giấy trắng, cách khe nửa mét. Máy ảnh nhìn qua tấm phim và thấy mỗi màu ở một chỗ riêng trên thang đo. Các độ dài vẽ đúng tỉ lệ, nhưng khe được vẽ rộng hơn thật. Không bao giờ mặt trời, không bao giờ tia laser và không bao giờ hình phản chiếu của chúng. Không bằng mắt, không bằng tấm phim và không bằng máy ảnh.
:::

Ánh sáng trắng đi qua khe hở và gặp tấm phim. Tấm phim bẻ mỗi màu đi một góc riêng, nên màu ấy vào máy ảnh từ phía bên. Máy ảnh làm đúng điều mắt bạn sẽ làm: nó nhìn ngược lại theo tia sáng, theo một đường thẳng, và thấy màu ấy trên vách hộp, bên cạnh khe hở. Trên chính tờ giấy thì không có màu nào. Nếu bạn mở nắp ra và nhìn dải giấy, nó màu trắng.

Vậy mỗi màu có một vị trí $x$ trên thang đo. Vị trí ấy, khe hở và tấm phim làm thành một tam giác vuông. Một cạnh ngắn là $x$, cạnh ngắn kia là chiều dài $L$ của hộp, và cạnh dài nhất là $\sqrt{x^2 + L^2}$. Sin của góc là cạnh đối diện chia cho cạnh dài nhất:

$$ \sin\theta = \frac{x}{\sqrt{x^2 + L^2}} . $$

Đặt điều này vào quy tắc của cách tử với $m = 1$, và góc biến mất:

$$ \lambda = d\,\frac{x}{\sqrt{x^2 + L^2}} . $$ {#eq:grt-scale}

Đó là toàn bộ thang đo của máy bạn. Ở vế phải có ba độ dài: khoảng cách khe của tấm phim, ghi trên bao phim; chiều dài của hộp, bạn đo một lần; và vị trí, bạn đọc.

| Bước sóng, nm | 400 | 450 | 500 | 550 | 600 | 650 | 700 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Vị trí $x$, mm | 61,2 | 69,3 | 77,5 | 85,8 | 94,3 | 103,1 | 112,1 |
| 1 mm ứng với, nm | 6,3 | 6,2 | 6,1 | 5,9 | 5,8 | 5,6 | 5,5 |

Bảng này dành cho $L = 300$ mm và 500 khe trong một milimét. Cả dải màu mà mắt thấy được nằm vừa trong 51 mm giấy, rộng chừng ba ngón tay.

## Một milimét là bao nhiêu nanômét? {#sec:grt-nm-per-mm}

Hãy nhìn dòng cuối của bảng. Nó cho biết thang đo tốt đến đâu. Nếu bạn đọc sai vị trí một milimét, bước sóng sẽ sai chừng 6 nm.

Con số này gần như nhau với mọi màu, vậy thang đo gần như là một đường thẳng (@fig:grt-ruler). Gần như thôi: một milimét ở vùng đỏ ứng với ít nanômét hơn một chút so với ở vùng lam. Nhiều người kẻ một đường thẳng qua hai màu đã biết, và ở khoảng giữa thì như thế đủ tốt. Ở hai đầu thì không.

::: figure fig:grt-ruler {fig=a3-04-ruler-and-colours width=1}
Bước sóng theo vị trí trên thang đo, với ba cái hộp. Đường nét đứt là đường thẳng, và nó cho thấy đường cong của hộp 300 mm cong ít đến mức nào. Tính từ @eq:grt-scale.
:::

Có hai cách làm thang đo mịn hơn. Bạn có thể dựng một cái hộp dài hơn. Với $L = 600$ mm, mỗi vị trí ra xa khe hở gấp đôi, và một milimét chỉ ứng với 3 nm. Hoặc bạn lấy một tấm phim có nhiều khe hơn trong một milimét. Với 1000 khe thay cho 500, các góc lớn hơn, và trong hộp 300 mm một milimét ứng với chừng 2 nm. Nhưng khi ấy màu đỏ 650 nm nằm ở 257 mm, mà hộp giày thì không rộng đến thế.

::: figure fig:grt-builder {fig=a3-04-box-builder interactive=box-builder width=1}
Hãy dựng cái hộp của riêng bạn. Trên bản in, bạn thấy ba cái hộp và chỗ các màu nằm trong đó. Trên bản web, bạn chọn chiều dài và tấm phim, rồi xem các màu có còn nằm vừa trên một thang đo 130 mm hay không.
:::

::: check chk:grt-longer-box
Bạn tìm được một cái hộp dài 450 mm và dùng chính tấm phim ấy. Ánh sáng 600 nm nằm ở đâu? Hãy dùng bảng trên, không cần tính sin nào nữa.
:::

## Ba sai số và một con số {#sec:grt-own-error}

Bạn đọc một vạch sáng ở 85,1 mm, và quy tắc nói 546 nm. Bạn chắc đến đâu? Một bước sóng không kèm độ không đảm bảo mới là nửa kết quả, nên ta đi qua @eq:grt-scale và hỏi từng độ dài một: ta biết nó rõ đến đâu?

::: example ex:grt-own-error (Cộng trừ bảy)
Bạn đọc $x$ chính xác đến 0,5 mm. Chiều dài $L = 300$ mm được biết đến 2 mm, vì tấm phim không phẳng và bìa cứng bị cong. Khoảng cách khe của tấm phim là 2000 nm, và ta coi như nó đúng trong vòng 1 phần trăm; bao phim không nói gì về điều này. Độ không đảm bảo ở 546 nm là bao nhiêu?

*Vị trí.* Một milimét ứng với 5,9 nm. Vậy 0,5 mm thành 3,0 nm.

*Chiều dài.* Tính bước sóng một lần với 300 và một lần với 302 mm. Nó thay đổi 3,4 nm.

*Tấm phim.* Bước sóng tỉ lệ với $d$. Một phần trăm của 546 nm là 5,5 nm.

*Gộp lại.* Ba sai số không liên quan gì đến nhau, nên bình phương của chúng cộng lại:

$$ \sqrt{\qty{3.0}{}^2 + \qty{3.4}{}^2 + \qty{5.5}{}^2} = \qty{7.1}{} \text{ nm}. $$

Vậy kết quả là 546 nm ± 7 nm.

*Có hợp lí không?* Với mắt bạn, ánh sáng lục 539 nm và 553 nm trông gần như nhau. Vậy cái hộp tốt ngang cảm nhận màu của bạn, và con số nói thật bạn đang có gì. Bạn sẽ sửa phần nào trước?
:::

Câu trả lời cho câu hỏi cuối nằm ở @fig:grt-errors. Tấm phim gây ra sai số lớn nhất, và sai số lớn dần về phía đỏ. Đọc thước kĩ hơn nữa thì chỉ phí công. Nếu bạn đọc vị trí tốt hơn mười lần, 7,1 nm chỉ giảm còn 6,4.

::: figure fig:grt-errors {fig=a3-04-three-errors-one-scale width=1}
Ba sai số gây ra bao nhiêu ở mỗi bước sóng, và cả ba gộp lại. Với màu nào thì tấm phim cũng là phần lớn nhất. Tính cho một cái hộp 300 mm.
:::

Đây là một quy tắc cho mọi máy đo, và nó đã có mặt trong hai chương vừa rồi. Các sai số cộng với nhau qua bình phương, nên sai số lớn nhất quyết định. Hãy lo cho sai số lớn nhất. Mọi thứ khác chỉ là đánh bóng.

## Một vạch mà bạn đã biết {#sec:grt-known-line}

Làm sao đo khoảng cách khe của tấm phim tốt hơn con số trên bao? Bạn không cần kính hiển vi. Bạn cần một thứ ánh sáng mà người khác đã đo kĩ bước sóng.

Các nguyên tử phát ra ánh sáng như thế. Một ngọn đèn có hơi natri áp suất thấp thì vàng, với hai vạch gần nhau đến mức cái hộp chỉ thấy một, ở 589,3 nm [@sansonetti2005]. Vài ngọn đèn đường cũ thuộc loại này. Bạn có thể nhìn một ngọn như thế từ trong phòng, qua cửa sổ đóng kín. Nếu không có, cứ đi tiếp mà không cần nó. Bài thực hành không đòi hỏi nó, và không ai mua hay mở một ngọn đèn vì chuyện này.

::: example ex:grt-known-line (Tấm phim tự nói ra khoảng cách khe)
Trong một cái hộp 300 mm, vạch vàng của natri phải nằm ở 92,5 mm. Bạn đọc được 93,5 mm. Khoảng cách khe của tấm phim là bao nhiêu?

Đảo @eq:grt-scale lại:

$$ d = \lambda\,\frac{\sqrt{x^2 + L^2}}{x} = \qty{589.3}{} \times \frac{\sqrt{\qty{93.5}{}^2 + 300^2}}{\qty{93.5}{}} = 1980 \text{ nm}. $$

Vậy có 505 khe trong một milimét chứ không phải 500. Từ giờ bạn dùng 1980 nm. Thang đo làm theo bao phim đã sai 4 nm ở vùng lam và 7 nm ở vùng đỏ (@fig:grt-known).

*Có hợp lí không?* Lệch 1 phần trăm đúng là mức ta đã tính đến. Nếu bạn tìm được 1800 nm, trước hết hãy tìm xem có nhầm lẫn gì với cây thước.
:::

::: figure fig:grt-known {fig=a3-04-one-known-line width=1}
Một tấm phim có 505 khe trong một milimét mà ta tưởng là 500. Nét đứt: thang đo theo bao phim đọc thừa bao nhiêu. Nét liền: thang đo sau khi dùng một vạch đã biết. Dải xám là độ không đảm bảo còn lại, do đọc hai vị trí, mỗi vị trí chính xác đến nửa milimét. Một mô hình.
:::

Và giờ có thêm một món quà. Một vạch đã biết không chỉ sửa cho tấm phim. Giả sử bạn còn đo sai chiều dài, 302 thay vì 300 mm. Khi ấy khoảng cách khe mà bạn tính ra cũng sai một chút, và sai đúng theo cách để vạch vàng ra kết quả đúng. Ở gần vạch vàng, hai cái sai bù trừ cho nhau. Trong cả khoảng đo của cái hộp, chúng để lại không quá 0,2 nm. Thứ còn lại là việc đọc hai vị trí, một của vạch đã biết và một của vạch bạn muốn đo. Gộp lại, chúng gây ra chừng 4 nm thay vì 7.

Đó là lí do phòng thí nghiệm nào cũng giữ một ngọn đèn có các vạch đã biết bên cạnh cái máy tốt nhất của mình. Đừng đo từng bộ phận của máy thật kĩ. Hãy cho một thứ đã biết đi qua tất cả, rồi chỉnh lại toàn bộ. Bạn đã gặp ý này với quả cân và với dung dịch trong Tập A1. Ở đây chất chuẩn là một nguyên tử, và một nguyên tử natri thì ở phố nào cũng như nhau.

::: check chk:grt-read-the-place
@fig:grt-check-place là một bức ảnh vẽ lại từ một cái hộp có $L = 300$ mm và tấm phim 500 khe trong một milimét. Ba vạch sáng nằm trên thang đo. Hãy đọc ba vị trí và tính các bước sóng, mỗi bước sóng kèm độ không đảm bảo.
:::

::: figure fig:grt-check-place {fig=a3-04-check-read-the-place width=1}
Dùng cho @chk:grt-read-the-place. Thang đo tính bằng milimét, số 0 nằm phía trên khe. Hình này được vẽ từ những vị trí tính ra.
:::
