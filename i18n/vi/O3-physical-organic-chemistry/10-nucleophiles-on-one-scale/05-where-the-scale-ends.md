---
title: Nơi cái thang kết thúc
source: content/O3-physical-organic-chemistry/10-nucleophiles-on-one-scale/05-where-the-scale-ends.md
source_hash: b021c321
translator: agent:vi-2026-12
reviewed_by: ""
---

Một công cụ không bao giờ nói "đừng dùng tôi ở đây" là một công cụ nguy hiểm. Công cụ này có bốn chỗ như thế.

## Không đường nào vượt qua trần {#sec:may-ceiling}

Hãy lấy ethanol 80 % có chloride trong đó, và cation nóng nảy nhất trong họ của chúng ta, $E = 5{,}47$. Phương trình nói $\lg k = 0{,}60 \times 18{,}47 = 11{,}1$ cho chloride. (Độ dốc là một ước lượng, nên hãy đọc nó là "mười hoặc hơn".) Nhưng hai chất không thể phản ứng nhiều lần hơn số lần chúng gặp nhau, và trong nước chúng gặp nhau khoảng $7 \times 10^{9}$ lần mỗi giây ở 1 mol/L (@ex:cro-limit-in-water). Vậy cation làm gì?

::: law law:may-ceiling (Cái trần) {evidence=lab:may-two-numbers lean="none: một giới hạn từ Tập P4, ở đây đọc ra từ các tốc độ đo được"}
Trong một chất lỏng, không hằng số nào của hai chất lớn hơn giới hạn khuếch tán $k_\mathrm{dif}$ của chất lỏng ấy. Chỗ nào @eq:may cho nhiều hơn thì các đường cong đi và kết thúc ở trần.
:::

::: figure fig:may-ceiling {fig=o3-10-ceiling-of-diffusion width=1}
Mười một hằng số đo được của một chất, DABCO trong acetonitrile, đọc từ một hình trong bài báo năm 2012 [@mayr2012]. Đến khoảng $\lg k = 8$, chúng đi theo đường thẳng của phương trình. Rồi chúng cong đi và kết thúc gần 9,8.
:::

DABCO là một amine có ba cánh tay buộc lại với nhau ở cả hai đầu, nên các nguyên tử nitrogen của nó để trống một phía. (Đó là một chất rắn dễ cháy, có hại khi nuốt phải, và làm hỏng mắt [@pubchem2026].) Với cation nóng nảy nhất của @fig:may-ceiling, đường thẳng sẽ cho $\lg k = 15{,}7$. Giá trị đo được là 9,8. Ở đó phương trình sai gần một triệu lần, mà nó chẳng hề đỏ mặt.

Bạn sửa được phần lớn chỗ này. Hai chất trước hết phải đến gần nhau, rồi mới phản ứng, và hai thời gian chờ cộng lại (@law:cro-way-and-act):
$$ \frac{1}{k} = \frac{1}{10^{\,s_\mathrm{N}(N+E)}} + \frac{1}{k_\mathrm{dif}}. $$ {#eq:may-with-ceiling}
Trong @fig:may-ceiling, đó là đường cong mảnh. Ở gần chỗ cong, nó nằm cao hơn các điểm hai đến ba lần. Vậy cách sửa này tốt, nhưng chưa hoàn hảo.

## Ai nhanh thì không kén chọn, nhưng khi nào? {#sec:may-choosy}

Bây giờ chúng ta phân xử được cuộc tranh cãi ở Mục 10.2. Người thứ hai nói rằng các chất nhanh ít kén chọn hơn. Hãy để một cation chọn giữa hai chất, và đếm xem nó thích chất tốt hơn đến mức nào.

::: figure fig:may-choosy {fig=o3-10-fast-means-not-choosy width=1}
4-Methylphenoxide nhanh gấp bao nhiêu lần chloride, cả hai trong nước, với các cation điềm tĩnh và nóng nảy. Đường cong tính ra từ @eq:may-with-ceiling và $k_\mathrm{dif} = 7{,}4 \times 10^{9}$ L/(mol s).
:::

(4-Methylphenol, acid của ion này, độc và gây bỏng da [@pubchem2026].) Với các cation điềm tĩnh, tỉ số thay đổi chậm, từ khoảng 190 ở $E = -9{,}45$ đến 63 ở $E = 0$. Đó là sự khác nhau nhỏ giữa hai độ dốc, trong khi chính chloride nhanh lên khoảng nửa triệu lần. Rồi giữa $E = 0$ và $E = 5{,}47$, tỉ số giảm xuống 4. Chất tốt hơn đã chạm trần và không nhanh thêm được nữa, còn chất kém hơn đuổi kịp. Với một cation còn nóng nảy hơn nữa, hai chất ngang nhau. (Đường của chloride dựa vào một cation làm mốc, nên các con số 190 và 63 chỉ là áng chừng. Đoạn cuối của đường cong thì không: cái trần định ra nó.)

Vậy đây là câu trả lời cho mục "Dự đoán". Điều đó tuỳ chất kia là ai. Giữa các chất *cùng một loại*, câu A gần đúng trên phần lớn cái thang, vì các đường của chúng gần như song song. Các amine và các ion của chương này có độ dốc từ 0,55 đến 0,70, còn các alkene từ 0,90 đến 1,09. Giữa hai loại thì câu A thất bại. Ở Mục 10.2, mười nghìn lần của styrene thành khoảng 230 lần của propan-1-amine, và ở đó chất nhanh hơn ít kén chọn hơn, như câu B nói. Ở đầu trên, câu B đúng cho mọi loại, vì một lí do đơn giản: ai nhận mọi người ngay lần gặp đầu tiên thì không chọn được. Câu C có một hạt sự thật mà chúng ta chưa xem đến. Nó ở ngay phần sau.

## Một base mạnh không phải là một chất nhanh {#sec:may-basic}

Một base trao một cặp electron cho một proton, và một tác nhân nucleophile trao nó cho một nguyên tử carbon. Nghe gần như là một. Nếu đúng thế thì chỉ cần một bảng p$K_\mathrm{a}$, và không ai cần đến $N$. Đồ thị nào sẽ cho thấy điều ấy?

::: figure fig:may-basic {fig=o3-10-basic-against-nucleophilic width=1}
Mười chất trong nước: $N$ theo p$K_\mathrm{a}$ của acid ứng với mỗi chất. Nếu cả hai con số đo cùng một thứ thì các điểm sẽ nằm trên một đường đi lên.
:::

Các điểm nằm thành một đám mây [@mayrdatabase2026; @iupac2026; @reich2024]. Hãy nhìn ba chỗ trong đó. (Hydroxide gây bỏng da và mắt, ammonia, các amine và 4-methylphenol cũng vậy. Ammonia độc khi hít phải, các amine dễ bắt lửa, còn propan-2-amine và 2,2,2-trifluoroethanol độc khi nuốt phải [@pubchem2026].)

- *Hydroxide và 4-methylphenoxide.* Hydroxide là base mạnh hơn gần bốn đơn vị. Nhưng với cation có $E = -5{,}53$, nó là chất chậm hơn, 1000 so với 67 000 L/(mol s). Nguyên tử oxygen nhỏ của nó ngồi trong một tấm áo nước chật.
- *Ba amine.* Con số của các ion ammonium là 10,7; 10,6 và 10,7. (Nguồn ghi con số ở giữa là *uncertain*, tức là không chắc chắn.) Với vai base, không ai phân biệt được chúng. Với vai tác nhân nucleophile, chúng có 13,33; 12,00 và 10,48.
- *Các ion halide.* Trong nước, chloride và bromide là những base vô vọng, vậy mà $N$ của chúng vẫn trên 10.

Ở ba amine có gì khác nhau? Một proton thì bé tí. Một nguyên tử carbon đến cùng với tất cả những gì gắn vào nó.

::: figure fig:may-crowd {fig=o3-10-crowded-partner-leaves-the-line width=1}
Ba amine có một, hai và ba láng giềng carbon cạnh nguyên tử nitrogen. Với một proton thì ở amine nào cũng còn chỗ. Với nguyên tử carbon của một cation mang hai vòng, cánh cửa cuối cùng rất hẹp.
:::

Với cation có $E = -5{,}53$, propan-1-amine có 23 000 L/(mol s) và 2-methylpropan-2-amine có 1700. Sự chen chúc tốn mất một thừa số 14. Cái giá này nằm *bên trong* $N$ của amine, cho những cánh cửa như ở họ cation của chúng ta. Với một cation có cửa hẹp hơn, giá sẽ cao hơn, và phương trình không thể biết điều đó. Đó là hạt sự thật trong câu C. Cơ sở dữ liệu nói thẳng: phương trình không có hiệu ứng không gian nào bên trong, và không nên dùng nó cho các chất cồng kềnh [@mayrdatabase2026].

::: remark {title="Đến nhanh, đi nhanh"}
Con số $N$ nói một liên kết được tạo ra nhanh đến đâu. Nó không nói liên kết ấy chắc đến đâu. DABCO và DMAP trong acetonitrile cho thấy điều đó. Với cùng một cation, DABCO nhanh gấp khoảng 1000 lần, nhưng liên kết của nó yếu hơn: hằng số cân bằng *nhỏ hơn* hơn một trăm lần [@mayr2012]. Vậy một tác nhân nucleophile tốt cũng có thể là một nhóm rời tốt. "Bao lâu nữa?" và "chắc đến đâu?" là hai câu hỏi, và $N$ chỉ trả lời câu thứ nhất.
:::

## Nó có thể lệch bao nhiêu? {#sec:may-error}

Một hằng số dự đoán mà không có sai số thì mới là nửa con số. Nhóm nghiên cứu nói thẳng về việc này. Với các cation làm mốc, độ lệch phần lớn nhỏ hơn một thừa số 2. Với hai chất đều nằm ngoài các bộ làm mốc, người ta phải tính đến một thừa số từ 10 đến 100 [@mayrdatabase2026].

::: figure fig:may-factor {fig=o3-10-factor-of-the-estimate width=1}
Mười ba hằng số, dự đoán và đo được, cho hai nhóm chất và một cation thuộc họ khác [@mayr2012]. Đường ở giữa là trúng hoàn toàn. Hai dải là một thừa số 10 và một thừa số 100.
:::

Trong @fig:may-factor, độ lệch tệ nhất là một thừa số 4,2. Thế là tốt hơn lời hứa. Nhưng mười ba điểm thân thiện không phải là một giấy phép.

Một thừa số 100 có phải là thảm hoạ không? Với một cuộc tổng hợp thì có thể. Với câu hỏi về hai cái lọ của chúng ta thì nhiều khi nó không quan trọng.

::: example ex:may-errors (Một thừa số 100 làm gì với một câu trả lời)
*Cation có $E = -4{,}72$ có chu kì bán huỷ dự đoán là 15 ms trong ethanol 80 %. Câu trả lời này còn lại gì nếu hằng số sai 100 lần?*

*Lời giải.* Chu kì bán huỷ nằm giữa $15/100 = 0{,}15$ ms và $15 \times 100 = 1500$ ms. Với một bàn tay đang rót, tất cả các giá trị ấy đều là "ngay lập tức".

*Kiểm tra.* Bây giờ lấy một cặp có 19 giờ (@ex:may-minus-five). Cũng thừa số ấy biến nó thành 12 phút hoặc 80 ngày. Ở đây ngăn kéo thay đổi thật, và bạn sẽ phải đo.
:::

Vậy hãy hỏi con số của bạn ở gần ranh giới của một ngăn kéo đến mức nào, rồi mới tin nó. Trên một cái thang bốn mươi luỹ thừa của mười, hai luỹ thừa là ít. Khi chọn giữa hai dung môi cho một cuộc tổng hợp, hai luỹ thừa là tất cả.

::: figure fig:may-check-trust {fig=o3-10-check-trust-or-not width=1}
Năm câu hỏi cho phương trình, dùng ở @chk:may-trust.
:::

::: check chk:may-trust
1. Với câu hỏi nào trong @fig:may-check-trust bạn sẽ tin câu trả lời, với câu nào chỉ tin luỹ thừa của mười, và với câu nào thì không tin gì cả? Lần nào cũng nêu lí do.
2. Phương trình cho $\lg k = 12{,}4$ với một cặp trong nước. Bạn ghi lại gì?
3. Một cation nóng nảy phản ứng với hai chất với cùng một tốc độ. Điều đó có nghĩa là chúng có cùng $N$ không?
4. Trong mười chất của @fig:may-basic, bạn sẽ lấy chất nào để cho một người bạn thấy rằng tính base và tính nucleophile là hai thứ? Vì sao chất ấy?
:::
