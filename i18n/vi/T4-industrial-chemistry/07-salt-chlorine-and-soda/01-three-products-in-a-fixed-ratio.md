---
title: Ba sản phẩm theo một tỉ lệ cố định
source: content/T4-industrial-chemistry/07-salt-chlorine-and-soda/01-three-products-in-a-fixed-ratio.md
source_hash: 2582f7e5
translator: agent:vi-2026-12
reviewed_by: ""
---

Một xưởng may có thể may nhiều áo xanh hơn và ít áo trắng đi. Rất tự nhiên khi nghĩ rằng nhà máy hoá chất cũng thế: bán được bao nhiêu mỗi thứ thì làm bấy nhiêu. Với muối và điện, nghĩ vậy là sai. Hãy đếm các electron, và bạn sẽ thấy vì sao.

## Hai electron, ba sản phẩm {#sec:brn-count}

Một bình điện phân có hai tấm kim loại. Dòng điện đưa electron đến một tấm, là cathode, và lấy electron đi khỏi tấm kia, là anode. Ở anode, các ion chloride nhường electron của mình. Ở cathode, nước nhận chúng.

$$ \text{anode:}\quad \ce{2Cl- -> Cl2 + 2e-} $$ {#eq:brn-anode}

$$ \text{cathode:}\quad \ce{2H2O + 2e- -> H2 + 2OH-} $$ {#eq:brn-cathode}

Hai electron rời đi ở một bên, và cũng hai electron ấy đến ở bên kia. Vậy hai nửa chỉ có thể xảy ra cùng nhau, một phân tử chlorine cho một phân tử hydrogen và cho *hai* ion hydroxide.

Còn một điều chưa xong. Bên phía anode, hai ion âm đã mất đi, còn bên kia thì có thêm hai ion âm. Nếu không có gì khác di chuyển, một bên của bình sẽ đầy điện tích dương, bên kia đầy điện tích âm, và dòng điện sẽ ngừng ngay tức khắc. Phải có cái gì đó đi ngang qua bình. Trong một bình hiện đại, đó là sodium: hai ion sodium đi sang bên có hydroxide. Ở đó chúng đứng cùng nhau thành xút.

::: figure fig:brn-three {fig=t4-07-three-from-one-cell width=1}
Phép đếm cho một phân tử chlorine: hai ion chloride, hai electron trong dây dẫn, hai ion sodium qua bức vách. Bên phải là một phân tử hydrogen và hai cặp xút. Không theo tỉ lệ.
:::

Cộng hai nửa lại, thêm sodium vào, và bạn có cả bình điện phân:

$$ \ce{2NaCl + 2H2O -> Cl2 + H2 + 2NaOH} $$ {#eq:brn-cell}

::: definition def:brn-chlor-alkali (Quá trình điện phân xút-clo) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Quá trình điện phân xút-clo** dùng dòng điện để tách một dung dịch muối đặc trong nước. Ba sản phẩm của nó là chlorine, xút (sodium hydroxide trong nước) và hydrogen, luôn luôn theo tỉ lệ của @eq:brn-cell.
:::

Đôi lời về từ ngữ, vì chữ "soda" trong nghề này chỉ hai thứ. *Xút*, tức soda ăn da, là sodium hydroxide, $\ce{NaOH}$, thứ soda của bình điện phân này. *Soda khan* là sodium carbonate (natri cacbonat), $\ce{Na2CO3}$, thứ soda của thuỷ tinh và bột giặt, và nó đến ở @sec:brn-stank. Trong mục này chỉ có loại thứ nhất, và chúng tôi gọi nó là xút. Chữ "soda" đứng một mình thì để dành cho loại thứ hai.

::: figure fig:brn-steps {fig=t4-07-count-by-steps interactive=count-the-pairs width=1}
Vẫn bình ấy, hết cặp electron này đến cặp electron khác. Bộ đếm bên dưới cho thấy không bước nào chỉ cho chlorine. Trong sách trên mạng, thanh trượt đi qua từng bước. Trang in cho thấy bình sau ba bước.
:::

Hãy thử ăn gian ở @fig:brn-steps. Dừng lại sau khi có chlorine và bỏ xút đi. Bạn không làm được, vì một bước lấy electron đi mà không đưa chúng đến đâu cả thì không phải là một bước. Đó là toàn bộ câu trả lời cho câu hỏi mở đầu. Chlorine có hai anh em sinh cùng, và cả ba ra đời trong cùng một khoảnh khắc.

## Từ mol đến tấn {#sec:brn-tonnes}

::: example ex:brn-ratio (Cái gì ra cùng một tấn chlorine)
Một tấn chlorine cần bao nhiêu muối, và cái gì ra cùng với nó?

Phương trình cho số mol, còn khối lượng mol cho số tấn. Một mol chlorine nặng 70,90 g. Nó cần hai mol muối, $2 \cdot 58{,}44 = \qty{116.88}{g}$, và cho hai mol sodium hydroxide, $2 \cdot 40{,}00 = \qty{79.99}{g}$, cùng một mol hydrogen, 2,016 g. Hãy chia mỗi số cho 70,90:

- muối: 1,648 t
- xút: 1,128 t
- hydrogen: 0,0284 t, tức 28,4 kg

Còn nước: hai mol bị dùng hết, $36{,}03/70{,}90 = \qty{0.508}{t}$. Hãy thử lại tổng. Đi vào là $1{,}648 + 0{,}508 = \qty{2.156}{t}$, và đi ra là $1 + 1{,}128 + 0{,}028 = \qty{2.156}{t}$.

*Nhìn lại.* Tính theo khối lượng, nhà máy làm ra *nhiều* xút hơn chlorine. Cái tên "nhà máy chlorine" chỉ là thói quen khi nói. Sản phẩm thứ ba nhẹ đến mức bạn có thể quên nó, nhưng không nhà máy nào quên: hydrogen rất dễ bắt lửa, và không khí có từ 4 đến 75 phần trăm hydrogen thì cháy hoặc nổ [@wikipediahydrogensafety2026]. Nhưng 28 kg hydrogen là 14 000 mol, đúng bằng số mol của chlorine.
:::

::: figure fig:brn-tonne {fig=t4-07-one-tonne-of-chlorine width=1}
Bản kê của một tấn chlorine, theo kiểu bạn sẽ gặp cho mỗi sản phẩm trong tập này. Các khối lượng tính từ phương trình. Lượng điện tính cho điện áp nhỏ nhất, còn @sec:brn-volts kể một bình thật cần bao nhiêu.
:::

Từ dành cho chuyện này là *sản phẩm đồng hành*. Ba sản phẩm có cùng thứ bậc. Phương trình không nói người ta muốn sản phẩm nào. Nếu một nhà máy vứt hydrogen đi thì *ở đó* hydrogen là chất thải. Ở nhà máy bên cạnh, nó có thể là nhiên liệu cho nồi hơi. Phương trình vẫn thế, chỉ cách gọi đổi theo người mua.

## Hai giá, một bình điện phân {#sec:brn-market}

Một tỉ lệ cố định làm gì với thị trường? Hãy lấy một nhà máy và sổ sách của nó cho một tấn chlorine *và* 1,128 tấn xút. Giả sử điện, muối, con người và nhà xưởng tốn 600 euro cho cặp này. Mọi giá ở đây đều do chúng tôi tự nghĩ ra. Nhà máy sống được nếu hai sản phẩm cộng lại đem về số tiền ấy:

$$ 1 \cdot p_{\mathrm{Cl}} + \qty{1.128}{} \cdot p_{\mathrm{NaOH}} = 600. $$ {#eq:brn-two-prices}

Ở đây $p_{\mathrm{Cl}}$ và $p_{\mathrm{NaOH}}$ là giá của một tấn, tính bằng euro. Một phương trình có hai ẩn thì có cả một đường thẳng các nghiệm (@fig:brn-prices).

::: figure fig:brn-prices {fig=t4-07-two-prices width=1}
Mọi cặp giá mà nhà máy vừa đủ sống. Chi phí do chúng tôi tự nghĩ ra. Ở dưới đường thẳng, nhà máy lỗ. Khi chlorine rẻ đi thì xút phải đắt lên, nếu không người ta tắt bớt bình cho đến khi nó đắt lên.
:::

Bây giờ hãy dùng nó cho dự đoán của bạn. Ít người cần chlorine hơn, nên giá của nó tụt từ A về phía B. Với giá xút cũ thì nhà máy sẽ lỗ, nên nó tắt bớt một số bình. Nhưng chlorine không làm ra thì xút cũng không ra. Những người làm xà phòng vẫn cần nhiều xút như trước. Xút thiếu, họ tranh nhau trả giá, và giá xút lên cho đến khi cả cặp lại đủ tiền. Vậy là xà phòng *đắt lên*, vì một cái ống mà không ai mua.

Có khi giá chlorine còn xuống dưới số không. Lúc ấy nhà máy trả tiền cho người đến lấy nó đi. Hãy nhìn đầu bên trái của đường thẳng: xút trả tiền cho tất cả.

::: check chk:brn-half-order (Một nửa chlorine)
::: figure fig:brn-check-half {fig=t4-07-check-half-the-chlorine width=1}
Một nhà máy và hai người khách của nó. Người làm ống gửi đến một đơn hàng mới.
:::

Mỗi ngày nhà máy làm ra 300 t chlorine, và tất cả đi đến người làm ống. Bây giờ người ấy chỉ lấy 150 t.

1. Trước kia nhà máy làm ra bao nhiêu xút, và bây giờ là bao nhiêu nếu nó theo đơn hàng mới?
2. Giám đốc nói: "Vậy thì ta cứ để các bình chạy như trước và thả chlorine ra ngoài." Vì sao đó không phải lối thoát?
3. Nhà máy giấy cần 300 t xút mỗi ngày. Bao nhiêu trong đó phải đến từ nơi khác? Hãy kể một nơi mà soda có thể đến từ đó không kèm chlorine. (Bạn có thể đoán. @sec:brn-ring có câu trả lời.)
:::

Ở nhà, chlorine gặp bạn tại một chỗ: thuốc tẩy được các nhà máy làm từ nó. Thuốc tẩy có một quy tắc, và quy tắc ấy không có ngoại lệ. *Không bao giờ trộn thuốc tẩy với bất cứ thứ gì*, không với chất tẩy rửa khác, không với acid, không với ammonia (amoniac). Đã có người chết vì những hỗn hợp như thế trong bếp và phòng tắm [@njbleach2026]. Thuốc tẩy chỉ dùng một mình, đúng như nhãn ghi, và mở cửa sổ.
