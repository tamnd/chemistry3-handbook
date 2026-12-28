---
title: Sạch đến đâu thì gọi là sạch?
source: content/P10-nuclear-and-radiochemistry/08-chemistry-with-invisible-amounts/04-how-clean-is-clean.md
source_hash: 5487aaa0
translator: agent:vi-2026-12
reviewed_by: ""
---

Chất mang dẫn lượng vết đi theo. Nó cũng mang theo một ít của mọi thứ khác. Nước nằm giữa các hạt, những ion khác bám ở mặt ngoài, và một chất đi kèm đã sang cùng mà không ai mời. Nếu chất đi kèm cũng phóng xạ, máy đếm sẽ đếm cả nó, và máy đếm không hỏi ai đang nói. Vậy mẫu phải sạch đến đâu, và làm sao bạn biết rằng nó sạch?

::: definition def:inv-radiochemical-separation (Sự tách hoá phóng xạ) {lean="none: một định nghĩa, không có gì phải chứng minh"}
**Sự tách hoá phóng xạ** dùng hoá học để tách các nuclit phóng xạ của những *nguyên tố khác nhau* ra khỏi nhau. Kết quả của nó được đánh giá theo độ phóng xạ, không theo khối lượng, và nó có giá trị cho một thời điểm được nêu rõ.
:::

Phần cuối của câu này có thể làm bạn ngạc nhiên. Chúng ta sẽ trở lại với nó.

## Một bước có màu {#sec:inv-one-step}

Không ai nhìn thấy một lượng vết. Vậy trước hết hãy nhìn một thứ có cùng phép tính mà lại nhìn thấy được: hai chất màu, một xanh lam và một vàng, trong nước. Trên mặt nước là một chất lỏng thứ hai không trộn lẫn với nước. Sau khi lắc, phần lớn chất xanh đã đi lên chất lỏng thứ hai, và phần lớn chất vàng ở lại bên dưới. Chương 12 của Tập A3 cho thói quen này một con số, *tỉ số phân bố* (@def:pre-distribution-ratio).

::: figure fig:inv-goes-over {fig=p10-08-share-that-goes-over width=1}
Hai chất màu và hai chất lỏng. Của chất xanh, 90 trong 100 phân tử đã đi lên. Của chất vàng, 1 trong 100 đã đi theo. Một cặp chất màu tự nghĩ ra.
:::

Lớp trên trông xanh, nhưng nó không tinh khiết. Cứ một trăm phân tử vàng thì một phân tử đã đi theo. Chất xanh cũng bị mất, vì cứ một trăm phân tử thì mười phân tử vẫn còn ở dưới. *Mỗi bước làm sạch, và mỗi bước phải trả giá.*

## Lần nữa, rồi lần nữa {#sec:inv-steps}

Bây giờ hãy tách lớp xanh ra và rửa nó bằng nước mới. Chuyện ấy lặp lại một lần nữa, với đúng những tỉ lệ ấy: 90 phần trăm chất xanh ở lại phía trên, còn chất vàng chỉ còn một phần trăm của những gì đã còn lại. Rồi một lần thứ ba.

::: derivation der:inv-repeated (Còn lại gì sau nhiều bước) {lean="none: tích của các thừa số bằng nhau"}
Trong mỗi bước, một phần $s$ của một chất ra đi, và phần $1-s$ ở lại. Sau bước thứ nhất còn $1-s$. Bước thứ hai lấy cùng tỉ lệ ấy của *những gì còn lại*, không phải của những gì có lúc đầu. Vì vậy ta nhân: $(1-s)(1-s)$. Sau $n$ bước, với $n$ ở đây là một con số đếm được,
$$ \frac{N_n}{N_0} = (1-s)^{n}. $$ {#eq:inv-repeated}
Đó là định luật của những phần chia nhỏ (@eq:pre-left-behind), với tỉ lệ được cho ngay. Phép tính cần một điều: tỉ lệ phải như nhau trong mỗi bước.
:::

::: example ex:inv-three-times (Ba lần)
*Câu hỏi.* Của chất đi kèm, 1 phần trăm ở lại trong mỗi bước. Của nuclit mà ta muốn, 90 phần trăm ở lại. Sau ba bước mỗi thứ còn bao nhiêu?

*Hãy đoán trước.* Bước thứ ba có đáng công không?

*Cách làm.* Với chất đi kèm, $s = 0{,}99$, và @eq:inv-repeated cho $0{,}01^3 = 10^{-6}$. Còn lại một nguyên tử trong một triệu. Với nuclit mà ta muốn, $s = 0{,}10$, và $0{,}90^3 = 0{,}73$.

*Nhìn lại.* Bước thứ ba làm mẫu sạch hơn một trăm lần và lấy mất một phần mười hàng tốt. Luỹ thừa làm nên điều đó. *Một tỉ lệ nhỏ, lặp lại, về không rất nhanh, còn một tỉ lệ lớn, lặp lại, thì đi chậm.* Vì vậy các nhà hoá học lặp lại ba lần một bước tàm tạm, chứ không đi tìm một bước hoàn hảo duy nhất.
:::

::: figure fig:inv-again {fig=p10-08-again-and-again width=1 interactive=again-and-again}
Phần còn lại của chất đi kèm sau một đến năm bước, với ba giá trị của tỉ lệ ở lại trong mỗi bước. Mỗi bậc đi xuống trên thang là mười lần. Trong bản đọc trên máy, bạn tự chọn tỉ lệ.
:::

::: figure fig:inv-clean-lost {fig=p10-08-clean-against-lost width=1}
Cùng những bước ấy làm gì với chất đi kèm và với nuclit mà ta muốn. Chất đi kèm giảm một trăm lần trong mỗi bước. Nuclit mà ta muốn mất một phần mười.
:::

Khi nào thì bạn dừng? Khi chất đi kèm nhỏ đến mức máy đếm không phân biệt được nó với mẫu trắng. Thêm bước nữa sau đó thì tốn hàng tốt và tốn thời gian, và thời gian cũng có giá, vì mẫu phân rã trong lúc bạn làm việc.

Làm sao bạn *biết* tỉ lệ của một bước? Bạn thử bước ấy với chất đi kèm, khi không có thứ gì khác. Hahn và Strassmann đã làm thế năm 1938. Câu hỏi của họ rất hệ trọng: liệu uranium (urani), thorium (thori) hay protactinium (protactini) có tình cờ kết tủa theo barium (bari) không? Họ để muối barium hình thành trong một dung dịch có độ phóng xạ khoảng 400 000 hạt mỗi phút từ những nguyên tố ấy, và không có chút nào của thứ họ tìm. Chất rắn chỉ cho 14 hạt mỗi phút [@hahnstrassmann1939]. Tức là một phần 29 000, trong một bước. Đó là *mẫu trắng* của cả con đường, cùng một ý như trong Tập A3 (@sec:pre-blank-goes-along). Không có con số tẻ nhạt này, lời tuyên bố lớn của mùa đông ấy đã không có sàn để đứng.

::: check chk:inv-how-many-steps
Trong @fig:inv-check-steps, mỗi đường thuộc về một cách làm sạch.

1. Một mẫu phải chứa ít hơn một phần mười nghìn của chất đi kèm. Mỗi cách cần bao nhiêu bước?
2. Nuclit mà ta muốn mất 5 phần trăm trong mỗi bước của cách A và 20 phần trăm trong mỗi bước của cách B. Cách nào giữ lại được nhiều hơn?
:::

::: figure fig:inv-check-steps {fig=p10-08-check-how-many-steps width=1}
Dùng cho @chk:inv-how-many-steps. Phần còn lại của chất đi kèm, sau mỗi bước, với hai cách làm sạch. Tự nghĩ ra.
:::

## Tinh khiết đến thứ Ba {#sec:inv-pure-until}

Barium-140 phân rã thành lanthanum-140, và chất này lại phân rã nữa, thành một loại cerium nằm yên. Giả sử bạn đã làm sạch barium tốt đến mức không còn một nguyên tử lanthanum nào. Bạn viết "tinh khiết" lên nhãn. *Bạn đã viết chữ ấy lúc mấy giờ?*

Một giờ sau, cứ một trăm phân rã của barium thì có 1,7 phân rã của lanthanum đi cùng. Một ngày sau là 35, so với phần barium còn lại. Không ai mắc lỗi cả. Chính barium tự làm ra chất đi kèm của mình.

::: figure fig:inv-lanthanum {fig=p10-08-lanthanum-grows-back width=1}
Barium-140 được tách khỏi nuclit con ở thời điểm không. Các chấm đặc đi theo nuclit mẹ, các chấm rỗng theo nuclit con. Sau 5,7 ngày cả hai có cùng độ phóng xạ. Từ đó trở đi nuclit con nhỉnh hơn một chút. Tính từ hai chu kì bán rã, 12,75 ngày và 1,68 ngày.
:::

Đây là chuỗi hai phân rã trong F1 (@eq:req-chain). Nuclit mẹ có chu kì bán rã 12,75 ngày, nuclit con 1,68 ngày [@iaealivechart2026]. Nuclit con lớn lên cho đến khi độ phóng xạ của nó bằng của nuclit mẹ (@eq:req-tmax), rồi cả hai cùng giảm. Sau ba ngày nó ở mức 0,64 độ phóng xạ ban đầu của barium, sau 5,7 ngày ở mức 0,74, và sau mười ngày ở mức 0,65.

Bây giờ hãy đọc bài báo năm 1939 bằng con mắt ấy. Một trong các độ phóng xạ trong barium cư xử thật lạ. Nó "tăng dần trong vài ngày, đạt đến một cực đại, rồi giảm". Từ sự tăng, các tác giả đọc ra một chu kì bán rã ngắn hơn 40 giờ, và từ sự giảm, khoảng 300 giờ [@hahnstrassmann1939]. Giá trị ngày nay là 40,3 giờ và 306 giờ. *Họ đã thấy barium-140 và lanthanum-140, và họ biết các thời gian trước khi biết các cái tên.* Một mẫu trở nên phóng xạ mạnh hơn khi nằm trong ngăn kéo đóng kín thì không bẩn, cũng không có ma. Nó có một nuclit con.

::: remark rem:inv-purity-date (Độ tinh khiết có ngày tháng)
Với một chất bền, câu "tinh khiết 99,9 phần trăm" vẫn đúng mãi trong chai. Với một chất phóng xạ, nó cần có ngày và giờ. Điều này cũng có thể là một món quà. Nếu một nuclit mẹ sống lâu cứ làm ra mãi một nuclit con sống ngắn, thì có thể lấy nuclit con từ cùng nuclit mẹ ấy hết lần này đến lần khác. F1 đã làm việc với một cặp như thế (@sec:req-generator).
:::
