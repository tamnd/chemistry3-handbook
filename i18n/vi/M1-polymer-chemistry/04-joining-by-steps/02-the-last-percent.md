---
title: Phần trăm cuối cùng
source: content/M1-polymer-chemistry/04-joining-by-steps/02-the-last-percent.md
source_hash: 2421d2f6
translator: agent:vi-2026-12
reviewed_by: ""
---

Một đường cong có thể che mất điều quan trọng. @fig:stg-length-against-conversion cho thấy độ dài trung bình theo độ chuyển hoá. Trên gần hết quãng đường, dường như chẳng có gì xảy ra. Rồi đường cong dựng lên như một bức tường.

::: figure fig:stg-length-against-conversion {fig=m1-04-length-against-conversion width=1 interactive=slide-the-conversion}
Độ dài trung bình theo phần các đầu đã phản ứng, khi hai loại đầu có số lượng bằng nhau. Bốn dấu nằm ở 90, 95, 98 và 99 phần trăm. Tính từ phương trình Carothers.
:::

## Hãy hỏi cái còn lại {#sec:stg-what-is-left}

Bức tường ấy do câu hỏi mà ra. Ta đã hỏi bao nhiêu đầu đã phản ứng. Hãy hỏi câu kia: *còn lại* bao nhiêu đầu? Ở 95 phần trăm còn 5 trong 100, ở 99,5 phần trăm thì tính ra còn một nửa của một đầu. Ít hơn mười lần, nên mạch dài gấp mười.

::: figure fig:stg-scale-that-opens-the-end {fig=m1-04-scale-that-opens-the-end width=1}
Vẫn phương trình ấy theo phần các đầu còn lại, trên một thang mà mỗi bước là một hệ số mười. Bức tường đã thành một đường thẳng. Kết quả tính.
:::

Trong @fig:stg-scale-that-opens-the-end, mỗi bước sang phải lấy đi chín phần mười số đầu tự do, và mỗi bước làm mạch dài gấp mười. Không bước nào hơn bước nào. Bạn cũng có thể nói thế này: *nửa số đầu, gấp đôi độ dài*.

Vậy một phản ứng phải đi xa đến đâu? Hãy đảo @eq:stg-carothers lại:
$$ p = 1 - \frac{1}{X_\mathrm{n}}. $$ {#eq:stg-wanted}

| Độ dài mong muốn, đơn vị | Độ chuyển hoá | Đầu tự do trong 1000 |
| --- | --- | --- |
| 10 | 0,900 | 100 |
| 50 | 0,980 | 20 |
| 100 | 0,990 | 10 |
| 200 | 0,995 | 5 |
| 500 | 0,998 | 2 |

Table: Giá của một độ dài. Từ 200 lên 500 đơn vị chỉ cần thêm ba đầu trong 1000 phản ứng.

Hãy so sánh với công việc của Tập O2. Ở đó hiệu suất 95 phần trăm nghĩa là 5 phần trăm số phân tử là một thứ khác. Bạn có thể tách chúng ra, vứt đi và giữ lại một sản phẩm tinh khiết. Ở đây thì không. Các đầu chưa phản ứng nằm ngay trên sản phẩm, mỗi đầu mạch một cái. Không cái lọc nào lấy chúng ra được.

## Monomer đi trước {#sec:stg-monomer-goes-first}

Trong đám đông của @fig:stg-who-joins-whom còn một điều bất ngờ nữa. Các phân tử đơn lẻ biến mất sớm. Còn lại bao nhiêu?

Một phân tử đơn lẻ là phân tử có cả hai đầu còn tự do. Xác suất để một đầu còn tự do là $1 - p$. Nếu hai đầu không biết gì về nhau, thì xác suất cho cả hai là
$$ (1-p)^2. $$ {#eq:stg-free-monomer}

Ở 50 phần trăm, đó là một phần tư của mọi đơn vị. Ở 90 phần trăm, đó là một đơn vị trong 100, mà mạch trung bình chỉ có 10 đơn vị. Vậy một phép phân tích không còn tìm thấy monomer nữa chẳng nói gì về các mạch dài. Gần như cả con đường đến chúng vẫn còn ở phía trước.

::: figure fig:stg-monomer-goes-first {fig=m1-04-monomer-goes-first width=1}
Hai thứ theo độ chuyển hoá. Đường cong đi xuống là phần các đơn vị còn là phân tử đơn lẻ. Đường đi lên là độ dài trung bình. Kết quả tính.
:::

Hãy giữ bức tranh này cho Chương 7. Ở đó các mạch mọc theo một cách khác: có mạch dài ngay từ phút đầu, bên cạnh rất nhiều monomer chưa phản ứng.

## Cái đuôi kéo dài bao lâu? {#sec:stg-tail}

Các đầu cuối cùng thì ít, mà ít đầu thì hiếm khi gặp nhau. Vậy đoạn cuối của phản ứng diễn ra chậm. Chậm đến đâu?

Ta cần một giả thiết. *Một đầu phản ứng nhanh như nhau ở mạch ngắn và ở mạch dài.* Đầu ấy không biết mạch của mình dài bao nhiêu. Cả một phân tử dài thì chậm chạp, nhưng cái đầu của nó chuyển động cùng vài đơn vị bên cạnh, và nó tìm bạn trong một vùng nhỏ. Đây là một mô hình, và là mô hình người ta thường dùng.

::: derivation der:stg-second-order (Độ dài lớn lên theo một đường thẳng) {lean="none: một định luật tốc độ và tích phân của nó"}
*Tốc độ.* Hai loại đầu có cùng nồng độ $c$. Một liên kết nối cần mỗi loại một đầu, nên
$$ -\frac{\mathrm{d}c}{\mathrm{d}t} = kc^2. $$

*Tích phân.* Đó là bậc hai của @der:fas-second-order. Từ nồng độ $c_0$ lúc đầu,
$$ \frac{1}{c} = \frac{1}{c_0} + kt. $$

*Độ dài.* Phần các đầu còn lại là $c/c_0 = 1 - p$. Nhân với $c_0$:
$$ X_\mathrm{n} = \frac{c_0}{c} = 1 + kc_0t. $$ {#eq:stg-line}
:::

Đây là tin tốt hay tin xấu? Mỗi giờ độ dài lớn thêm cùng một lượng. Nó không chậm lại. Nhưng các *liên kết nối* thì hình thành ngày càng chậm, vì còn ít đầu. Đường vẫn thẳng, vì mỗi đơn vị mới của trung bình cần ít liên kết nối hơn đơn vị trước nó.

::: figure fig:stg-length-is-a-line-in-time {fig=m1-04-length-is-a-line-in-time width=1}
Một phản ứng, vẽ theo hai cách. Độ chuyển hoá tăng nhanh rồi bò chậm. Độ dài trung bình là một đường thẳng. Đơn vị thời gian là khoảng thời gian mà nửa đầu cần đến. Kết quả tính.
:::

::: example ex:stg-time-of-the-tail (Mười đơn vị và một trăm)
Một phản ứng theo đúng @eq:stg-line. Nó cần một giờ để đưa độ dài trung bình từ 1 lên 10. Khi nào nó ở 100?

Trung bình phải tăng 9 đơn vị để đến mốc thứ nhất và 99 đơn vị để đến mốc thứ hai. Theo quy tắc, mỗi giờ nó tăng như nhau, vậy thời gian là $99/9 = 11$ giờ.

Trong giờ đầu tiên, 90 phần trăm số đầu phản ứng. Trong mười giờ sau đó, thêm 9 phần trăm.
:::

Các phản ứng thật thuộc loại này thì cong đi. Nhựa nóng chảy đặc sánh lại, các đầu gặp nhau chậm hơn, và nước có đường ra dài hơn. Một đường cong thật ở @sec:stg-solid cho thấy chỗ cong ấy. Nhưng bài học chính vẫn còn nguyên: mạch dài là chuyện kiên nhẫn, và sự kiên nhẫn ấy không dành cho khối lượng. Nó dành cho vài đầu cuối cùng.

::: figure fig:stg-check-what-conversion {fig=m1-04-check-what-conversion width=0.9}
Ba mẫu trên thang của cái còn lại. Các con số trên trục là phần các đầu tự do.
:::

::: check chk:stg-the-last-percent
1. Hãy đọc độ dài trung bình của các mẫu R, S và T trên @fig:stg-check-what-conversion. Độ chuyển hoá của chúng là bao nhiêu?
2. Một mẻ đi từ 98 lên 99 phần trăm, mẻ kia từ 50 lên 51. Cả hai tạo ra cùng một số liên kết nối. Ở mỗi mẻ, độ dài trung bình tăng theo hệ số nào?
3. Ở $p = 0{,}95$, phần nào của các đơn vị còn đơn lẻ?
4. Một phản ứng có độ dài lớn lên theo đường thẳng cần hai giờ để đi từ 1 lên 21 đơn vị. Nó cần bao lâu để đi từ 101 lên 121?
:::
