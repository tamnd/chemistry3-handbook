---
title: Tốt đến đâu thì đủ?
source: content/B3-molecular-biology-for-chemists/09-the-ribosome/05-how-good-is-good-enough.md
source_hash: e45a229e
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn đã biết ribosome mắc ít lỗi bằng cách nào, và biết rằng sự cẩn thận tốn GTP và thời gian. Nó mắc ít lỗi đến mức nào? Và vì sao một tế bào dừng ở đó mà không trả thêm?

## Nó sai thường xuyên đến đâu? {#sec:rbs-how-often-wrong}

Phần lớn các phép đo nằm giữa một amino acid sai trên 1000 ($10^{-3}$) và một trên 10 000 ($10^{-4}$) cho mỗi từ [@kramer2007]. Đó là các giá trị trung bình. Các từ khác nhau rất nhiều, và bài thực hành trên giấy của chương này nói về điều đó.

Thế là tốt hay xấu? Hãy so sánh nó với những bước khác trên con đường từ gen đến protein.

::: figure fig:rbs-ladder {fig=b3-09-ladder-of-errors width=1}
Các tỉ lệ lỗi trên một thang luỹ thừa của mười. Việc sao chép và việc làm ra lời nhắn được tính cho một chữ, việc nạp và ribosome cho một từ. Số thứ nhất là của *E. coli* [@niccum2018], số thứ ba của vài vi khuẩn [@traverse2016]. Những số khác là số tròn từ các bộ sưu tập [@kramer2007; @bionumberserrors2026].
:::

Cái thang của @fig:rbs-ladder có một thứ tự dễ thấy. Bản chép của gen tốt nhất và bỏ xa các bước khác, với một lỗi trên khoảng 5 tỉ chữ. Lời nhắn kém đi hơn 100 000 lần. Ribosome kém nhất.

Có một vạch cần nói cẩn thận. Việc nạp đứng ở một phần triệu, nhưng đó là một số tròn cho mọi loại gộp lại. Trường hợp khó nhất, valine ở chỗ của isoleucine, lọt qua khoảng một lần trên 10 000 (@sec:cdn-two-looks).

## Những chuỗi không có lỗi {#sec:rbs-faultless}

Một lỗi trên 1000 làm gì với cả một chuỗi? Gọi $f$ là tỉ lệ lỗi cho một từ. Một từ được đọc đúng với xác suất $1 - f$. Để một chuỗi không có lỗi, cả $n$ từ đều phải đúng, hết từ này đến từ khác:
$$ \text{tỉ lệ không có lỗi} = (1 - f)^n . $$ {#eq:rbs-faultless}

::: example ex:rbs-faultless (Chuỗi ngắn và chuỗi dài)
Hãy lấy $f = 10^{-3}$. Với chuỗi 110 amino acid cho ra insulin, và với một chuỗi 300, các tỉ lệ là
$$ \qty{0.999}{}^{110} = \qty{0.896}{}, \qquad \qty{0.999}{}^{300} = \qty{0.741}{} . $$

Với $f = 10^{-4}$, chúng là 0,989 và 0,970.

*Tính ngược lại.* Với $f$ nhỏ, tỉ lệ này xấp xỉ $\mathrm{e}^{-nf}$. Với 300 từ thì đó là $\mathrm{e}^{-0{,}3} = 0{,}741$. Trong 1000 chuỗi loại này có 300 lỗi, và chúng nằm trong 259 chuỗi. Vài chuỗi có hai lỗi.
:::

Đây là câu trả lời cho dự đoán ở đầu chương: 74 %. Bạn đã nói 99 %? Vậy là bạn nghĩ đến một từ. Bạn đã nói 30 %? Vậy có lẽ bạn đã trừ quá nhiều: 300 lỗi trong 1000 chuỗi không phải là 700 chuỗi có lỗi.

::: figure fig:rbs-faultless {fig=b3-09-faultless-chains width=1}
Số chuỗi không có lỗi theo độ dài, với ba tỉ lệ lỗi cho mỗi từ. Các vạch đứt đứng ở 110 và ở 300 amino acid.
:::

Hãy nhìn đường cong thấp nhất của @fig:rbs-faultless. Với một lỗi trên 100 từ, gần như mọi chuỗi dài đều có lỗi. Đó là điều một phép thử duy nhất với 12 kJ/mol làm được. *Vậy phép thử thứ hai không phải là thứ xa xỉ.* Không có nó thì không thể có protein dài. Protein của một sinh vật càng dài thì ribosome của nó phải càng tốt.

## Vì sao không tốt hơn? {#sec:rbs-why-not-better}

Vậy vì sao không phải là một lỗi trên một triệu? Ba lí do gặp nhau ở đây.

**Một protein sai chỉ là một trong nhiều bản, và nó không tồn tại lâu.** Nhiều thay đổi một amino acid ảnh hưởng ít đến một protein. Nếu một bản hỏng, hàng trăm bản khác làm việc. Sau một thời gian, tế bào tháo nó ra. Một lỗi trong gen là chuyện khác. Nó cho ra bản hỏng suốt đời tế bào, và nó được truyền lại. Vậy sự cẩn thận đứng ở nơi mà lỗi ở lại. *Một tế bào cẩn thận nhất với bản gốc và ít cẩn thận nhất với bản chép dùng rồi bỏ.*

**Sự cẩn thận tốn các ứng viên đúng.** Bạn đã thấy điều này ở @fig:rbs-errors-against-price. Một cỗ máy đợi lâu hơn thì ném ra nhiều ứng viên đúng hơn, sau khi chúng đã trả tiền.

**Sự cẩn thận tốn thời gian.** Năm 2012, người ta đo điều này cho ribosome của *E. coli* trong ống nghiệm. Ribosome được làm cho càng chính xác thì nhận RNA vận chuyển đúng càng chậm, và hai con số ấy nằm trên một đường thẳng [@johansson2012]. Năm 2019, người ta tìm thấy các amino acid sai trong protein của cả tế bào nhờ khối lượng của chúng. Chúng nằm thường xuyên hơn ở những chỗ mà ribosome chạy nhanh [@mordret2019].

Bây giờ hãy nghĩ đến một vi khuẩn trong một nồi thức ăn. Kẻ nào phân chia trước thì thắng cả nồi. Nếu ribosome của nó cẩn thận gấp mười lần và chậm đi một nửa, nó sẽ thua một láng giềng cẩu thả. Nếu chúng cẩu thả, quá nhiều protein của nó sẽ vô dụng. Giữa hai thái cực ấy có một chỗ tốt nhất, và đó không phải là không có lỗi nào. Một trong các bài tập để bạn tính nó cho một mô hình đơn giản.

## Cỗ máy trong một hơi {#sec:rbs-one-breath}

Hãy nhìn lại những gì bạn có. Một cỗ máy bằng RNA giữ hai đầu cạnh nhau, và chừng ấy đủ để nối chúng. Nó để mọi RNA vận chuyển đã nạp đến thử, và nó chỉ xét xem ba cặp có đúng hình dạng hay không. Phép thử ấy yếu. Vì vậy nó được làm hai lần, và một GTP ở giữa làm cho lần thứ hai có giá trị. Bản thân liên kết được trả bằng việc nạp. Mỗi amino acid tốn bốn liên kết phosphate, và ở mức $10^{-3}$, chín trên mười chuỗi ngắn không có lỗi nào.

Không ai trong cỗ máy này biết protein là gì. Không bộ phận nào của nó phân biệt được alanine với glycine. *Thế mà văn bản của một gen vẫn thành một protein với đúng thứ tự, 20 từ trong một giây.*

Nhiều thuốc chống vi khuẩn tác động lên ribosome của chúng, vì các ribosome ấy được cấu tạo hơi khác của chúng ta [@wikipediaribosome2026]. Những chất nào làm điều này, và chúng ngồi trong cỗ máy ra sao, là chuyện của Tập B25.
