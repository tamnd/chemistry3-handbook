---
title: Không phải mọi hình
source: content/B1-biochemistry/05-folding/04-not-all-shapes.md
source_hash: b4731f69
translator: agent:vi-2026-12
reviewed_by: ""
---

Hình tự nhiên là hình có năng lượng Gibbs thấp nhất. Điều đó cho biết chuỗi kết thúc ở đâu. Nhưng chuỗi *tìm ra* hình ấy bằng cách nào? Nó không nhìn thấy hình ấy. Nó chỉ biết chuyển động, vì nước xô nó từ mọi phía.

## Một phép tính không thể đúng {#sec:fld-levinthal}

Năm 1969, Cyrus Levinthal làm một phép tính mà ai học về protein cũng nên tự làm một lần. Phép tính bắt đầu từ ý nghĩ nghe tự nhiên nhất: chuỗi thử hết hình này đến hình khác cho đến khi trúng hình đúng.

::: example ex:fld-levinthal (Thử hết mọi hình thì mất bao lâu?)
Một chuỗi có 100 gốc. Mỗi cặp góc có ba vùng mở trên bản đồ của @sec:pep-measured. Mỗi giây chuỗi thử $10^{13}$ hình, gần bằng nhịp rung nhanh nhất của các nguyên tử. Nó cần bao lâu để thử hết?

*Lời giải.* Có $3^{100} = 5{,}2 \times 10^{47}$ hình. Với $10^{13}$ hình mỗi giây, việc này mất $5{,}2 \times 10^{34}$ s. Một năm có $3{,}16 \times 10^7$ s, vậy đó là $1{,}6 \times 10^{27}$ năm.

*Kiểm tra.* Hãy tính bằng số lần mười. $\log_{10} 3 = 0{,}477$, nên $3^{100}$ là $10^{47{,}7}$. Bớt 13 cho số lần thử mỗi giây và 7,5 cho số giây trong một năm, còn lại $10^{27{,}2}$. Vũ trụ mới khoảng $1{,}4 \times 10^{10}$ năm tuổi, chẳng là gì khi đặt bên cạnh.
:::

Còn các chuỗi có thật? Nhiều protein nhỏ cuộn gấp trong vài phần nghìn giây, và những protein nhanh nhất chỉ cần vài phần triệu giây [@wikipediafolding2026]. Vậy phép tính sai hơn ba mươi lần mười. Người ta gọi đây là *nghịch lí Levinthal*. Dù khéo đổi các con số đến đâu cũng không cứu được nó. Nếu mỗi gốc chỉ có hai vùng mở thay vì ba, vẫn mất hàng tỉ năm (@fig:fld-count-time).

::: figure fig:fld-count-time {fig=b1-05-count-against-time width=0.97}
Thời gian để một chuỗi thử hết mọi hình, mỗi giây $10^{13}$ lần thử, khi mỗi gốc có hai và có ba vùng mở. Dải ở dưới cùng cho thấy các protein nhỏ có thật cuộn gấp nhanh đến đâu.
:::

Khi một phép tính sai đến thế, hẳn có một ý nghĩ trong đó sai. Ý nào? Levinthal không hề nghi ngờ việc protein cuộn gấp. Ông muốn chỉ ra rằng *chuỗi không thử hết mọi hình* [@wikipedialevinthal2026].

## Xuống dốc {#sec:fld-funnel}

Hãy nghĩ đến một ổ khoá có một trăm vòng, trên mỗi vòng có ba chữ cái. Nếu chỉ khi đúng cả từ thì khoá mới mở, bạn phải thử $3^{100}$ từ. Bây giờ hãy đổi một điều: vòng nào đứng đúng chỗ thì kêu tách, và bạn không chạm vào vòng ấy nữa. Mỗi vòng cần nhiều nhất ba lần thử, cả ổ khoá cần 300 lần. Số từ vẫn như trước. Điều đã đổi là một câu trả lời *đúng một phần* giờ đã hơn một câu trả lời sai.

Chuỗi cũng có một thứ giống tiếng tách ấy. Một vòng xoắn gồm toàn những gốc láng giềng, nên hình thành được ngay, trong khoảng một phần mười triệu giây [@wikipediafolding2026]. Vòng xoắn ấy không chắc, và lại mở ra. Nhưng khi hai đoạn như thế chạm nhau bằng mặt như dầu, cả hai cùng bền hơn. Mỗi chỗ chạm đúng làm cho chỗ chạm kế tiếp dễ đến hơn. Tiếng tách này mềm, và một vòng đã đúng vẫn có thể trượt lại. Dù vậy, cuộc tìm kiếm không còn mù quáng nữa.

Người ta hay vẽ điều này thành một *phễu cuộn gấp* (@fig:fld-funnel). Bề rộng cho biết chuỗi còn bao nhiêu hình. Độ sâu cho biết năng lượng của một hình cùng với nước quanh nó. Ở trên cao, phễu rộng: một chuỗi lỏng lẻo với vô số hình. Càng xuống càng hẹp, vì càng ít hình có được nhiều chỗ chạm tốt đến thế. *Không có con đường định sẵn.* Mỗi chuỗi đi xuống theo lối của mình, như những giọt mưa rơi khắp các sườn một thung lũng rồi cùng về một cái hồ.

::: figure fig:fld-funnel {fig=b1-05-folding-funnel width=0.97}
Một cái phễu cho sự cuộn gấp, vẽ để giải thích chứ không phải đo được. Có nhiều lối đi xuống. Cái hố ở bên sườn giữ chuỗi lại một thời gian trong một hình sai. Đáy phễu là trạng thái tự nhiên.
:::

Thành phễu không nhẵn. Bên sườn có những cái hố: những hình có vài chỗ chạm sai, phải mở ra lại thì chuỗi mới đi tiếp được. Hố làm cho sự cuộn gấp chậm lại. Một cầu S-S sai là một cái hố sâu, và vì thế ribonuclease cần nhiều giờ. Một proline có liên kết peptide nằm sai phía là một cái hố khác (@sec:pep-flat).

## Một chuỗi mà bạn đếm được đến cùng {#sec:fld-lattice}

Chuỗi thật có quá nhiều hình để lập danh sách. Vậy hãy lấy một món đồ chơi. Đặt sáu hạt lên giấy kẻ ô, mỗi hạt ở một góc ô, và hạt nào cũng nằm ngay cạnh hạt trước. Hai hạt không được ở cùng một chỗ. Có bao nhiêu hình? Nếu coi một hình và ảnh trong gương của nó là một, và không đếm những hình chỉ xoay đi, thì có 36 hình.

Bây giờ hãy cho các hạt chữ cái. Hạt 1, 4 và 6 như dầu, các hạt khác phân cực. Hai hạt như dầu nằm cạnh nhau mà không phải là láng giềng trên chuỗi thì tạo thành một *chỗ chạm*. Hãy xem cả 36 hình ở @fig:fld-lattice. 28 hình không có chỗ chạm nào, 7 hình có một, và *chỉ đúng một hình có hai*. Món đồ chơi này có một trạng thái tự nhiên, và chính các chữ cái đã chọn ra trạng thái ấy.

::: figure fig:fld-lattice {fig=b1-05-little-lattice-chain width=1}
Cả 36 hình của một chuỗi sáu hạt trên giấy kẻ ô. Các hạt như dầu có màu vàng đất. Khung đậm đánh dấu hình duy nhất có hai chỗ chạm.
:::

Cho mỗi chỗ chạm đáng giá 10 kJ/mol, bằng một nanômét vuông bề mặt như dầu. Khi đó ở 25 °C, hình tốt nhất có 88 phần trăm số chuỗi, còn 35 hình kia chia nhau phần còn lại. Ở 100 °C, hình tốt nhất có 76 phần trăm. Ở đây bạn nhìn thấy điều vốn nằm khuất trong các công thức của mục trước: *một* hình tốt đứng trước *nhiều* hình kém, và nhiệt thêm sức nặng cho phía đông hơn.

Món đồ chơi cũng cho thấy số hình tăng nhanh đến đâu. Với 4, 6, 8, 10 và 12 hạt, có 5, 36, 272, 2034 và 15 037 hình. Cứ thêm một hạt thì số hình tăng gần ba lần.

## Trong đám đông {#sec:fld-helpers}

Tế bào không phải là một dung dịch loãng. Ở Chương 1 bạn đã thấy tế bào chật đến mức nào. Một chuỗi mới, còn để các mạch bên như dầu ở phía ngoài, có thể dính vào chuỗi bên cạnh trước khi cuộn gấp xong, như trong lòng trắng trứng. Tế bào có những protein giúp tránh chuyện này. Chúng gọi là *chaperone*.

Một chaperone, có ở vi khuẩn và ở các nhà máy điện trong tế bào của chính chúng ta, là một cái thùng. Hai vòng, mỗi vòng bảy chuỗi lớn, ghép thành cái thùng ấy, và trong mỗi vòng có một khoang rỗng (@fig:fld-helpers). Một chuỗi mở bám vào vành như dầu của khoang. Rồi ATP gắn vào, một cái nắp đậy thùng lại, và thành trong giờ có các nhóm phân cực. Chuỗi rời thành, rơi vào một căn phòng nhỏ của riêng mình. Ở đó, chuỗi cuộn gấp mà không có chuỗi nào khác ở gần. Một lúc sau, nắp lại mở ra [@wikipediagroel2026].

::: figure fig:fld-helpers {fig=b1-05-helpers-of-folding width=1}
Một cái thùng cho mỗi chuỗi một căn phòng riêng, qua ba bước. Cái thùng không biết hình nào là đúng. Việc của nó chỉ là giữ các chuỗi khác ở xa.
:::

Hãy để ý điều mà cái thùng *không* làm. Trong thùng không có khuôn, cũng không có bản vẽ, và cùng một cái thùng phục vụ nhiều chuỗi khác nhau. Vậy kết quả của Anfinsen vẫn đứng vững. Các chữ cái quyết định hình dạng, còn kẻ giúp việc cho chúng thời gian và chỗ.

Còn nếu không ai giúp thì sao? Cuối @sec:pep-sheet có một câu hỏi để ngỏ. Một phiến có hai mép vẫn còn liên kết được, và lúc nào cũng có thể có một dải khác đến. Nếu các dải của nhiều chuỗi đã mở nằm xuống cạnh nhau, mép kề mép, thì không gì chặn hàng ấy lại. Những sợi dài và mảnh hình thành, và chúng không tan. Chúng gọi là *amyloid*, và người ta tìm thấy chúng trong một số bệnh của não và của các cơ quan khác [@wikipediafolding2026]. Các bệnh ấy bắt đầu ra sao thì vẫn đang được nghiên cứu. Muốn hỏi về chúng thì người đúng để hỏi là bác sĩ, chứ không phải một cuốn sách về protein.

::: check chk:not-all-shapes
1. Câu "Chuỗi thử hết mọi hình, nhưng chỉ trong chớp mắt" sai ở đâu?
2. Trong cái phễu, bề rộng, độ sâu và một cái hố bên sườn chỉ điều gì?
3. Chuỗi đồ chơi có một hình có hai chỗ chạm và 35 hình khác. Vì sao ở 100 °C phần của hình tốt nhất nhỏ hơn?
4. Một cái thùng giúp protein cuộn gấp. Có người nói: "Vậy hình dạng đến từ cái thùng." Bạn trả lời thế nào?
:::
