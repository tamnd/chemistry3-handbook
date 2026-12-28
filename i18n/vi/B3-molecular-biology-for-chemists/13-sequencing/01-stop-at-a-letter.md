---
title: Dừng ở một chữ
source: content/B3-molecular-biology-for-chemists/13-sequencing/01-stop-at-a-letter.md
source_hash: 6b1254bb
translator: agent:vi-2026-12
reviewed_by: ""
---

Không ai nhìn thấy được một chữ của DNA trong ống. Một phân tử C và một phân tử T trông giống nhau đối với mắt, và khối lượng của chúng gần bằng nhau. Nhưng một *độ dài* thì nhìn thấy được: một khối gel xếp các mạch theo độ dài. Vậy đây là mẹo của cả mục này. *Hãy biến các chữ thành các độ dài.*

## Bớt một nhóm OH {#sec:sqc-one-oh-less}

Polymerase thêm mỗi chữ mới vào đầu 3′ của mạch đang dài ra. Nhóm OH ở đầu này tạo ra liên kết (@sec:rpl-three-phosphates). Bây giờ hãy đưa cho enzyme một chữ không có OH ở đó, chỉ có H. Base của nó đúng, ba nhóm phosphate của nó đúng, và nó vừa với cái túi. Enzyme nhận nó và gắn nó vào như mọi chữ khác.

Rồi chữ tiếp theo đến, và không có gì để gắn nó vào.

::: figure fig:sqc-one-oh-less {fig=b3-13-one-oh-less width=1}
Đầu của một mạch đang dài ra. Bên trái là đơn vị thường, có nhóm OH tấn công được chữ tiếp theo. Bên phải là chữ chặn, với H ở chỗ ấy.
:::

Chuỗi này đã xong hẳn. Ta gọi một chữ như thế là *chữ chặn*. So với RNA, đơn vị thường đã mất một nhóm OH, nhóm ở carbon 2′. Chữ chặn đã mất thêm nhóm thứ hai, nên tên hoá học của nó là dideoxynucleotide.

Một ống chỉ có chữ chặn thay cho mọi chữ thì vô dụng, vì chuỗi nào cũng kết thúc ngay ở bước đầu tiên. Vậy chữ chặn phải *hiếm*. Hãy lấy một ống có một loại khuôn, một đoạn mồi, một polymerase và cả bốn chữ thường. Thêm vào đó một ít của một loại chữ chặn, chẳng hạn của G. Giờ nhiều triệu chuỗi dài ra dọc theo cùng một khuôn. Mỗi khi một chuỗi cần một chữ G, phần lớn các lần nó nhận chữ thường và đi tiếp. Thỉnh thoảng nó nhận chữ chặn và kết thúc.

Cuối cùng bạn có gì? Những chuỗi đã dừng ở chữ G thứ nhất, những chuỗi khác dừng ở chữ thứ hai, thứ ba, và cứ thế. Chuỗi nào cũng kết thúc bằng một chữ G, và *không chuỗi nào dừng ở chỗ khác.*

::: figure fig:sqc-stopped {fig=b3-13-stopped-at-each-letter width=1}
Một đoạn của gen insulin sau đoạn mồi chỉ sang phải. Trong ống có chữ chặn của G, các chuỗi kết thúc ở các chữ 2, 4, 6 và 7, và không ở chỗ nào giữa chúng.
:::

## Bốn làn thành một văn bản {#sec:sqc-ladder}

Một ống cho biết các chữ G ở đâu. Bốn ống, mỗi ống một chữ chặn khác, cho biết tất cả. Hãy xếp bốn hỗn hợp cạnh nhau theo độ dài, như trong @sec:wgh-net. Chuỗi ngắn nhất chạy xuống xa nhất. Nó đã kết thúc ở chữ đầu tiên sau đoạn mồi, và làn mà nó nằm cho biết đó là chữ nào. Vạch kế tiếp ở phía trên dài hơn một chữ. Và cứ thế, từng nấc một.

::: figure fig:sqc-ladder {fig=b3-13-ladder-to-text width=1 interactive=ladder-to-text}
Bốn ống, bốn làn. Hãy đọc từ dưới lên: mỗi nấc lên là thêm một chữ. Trong hình động, bạn có thể đi qua từng nấc.
:::

Vậy quy tắc thì ngắn. *Từ dưới lên trên, bạn đọc mạch mới từ 5′ đến 3′.* Phía dưới là chỗ bắt đầu, vì chuỗi đã dài ra từ đó. Và văn bản mà bạn đọc là văn bản của mạch mới. Khuôn mang các chữ bạn, theo hướng ngược lại.

::: definition def:sqc-dna-sequencing (Sự giải trình tự DNA) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự giải trình tự DNA** là mọi phương pháp tìm ra thứ tự các chữ trong một mạch DNA. Phương pháp của mục này, dùng những chuỗi bị dừng, có tên là *phương pháp Sanger*.
:::

Frederick Sanger, S. Nicklen và Alan Coulson công bố nó năm 1977 và thử nó trên văn bản của phage ΦX174 [@sanger1977]. Người ta thấy được các vạch vì một trong các thành phần có tính phóng xạ và làm đen một tấm phim. Ngày nay một chất màu làm việc ấy.

::: figure fig:sqc-check-ladder {fig=b3-13-check-read-the-ladder width=1}
Một cái thang dành cho bạn. Cả bốn ống có cùng một đoạn mồi.
:::

::: check chk:sqc-read-the-ladder
Hãy nhìn @fig:sqc-check-ladder.

1. Đọc văn bản và viết hai đầu của nó bên cạnh.
2. Ở chỗ này khuôn có văn bản nào? Hãy viết nó cũng từ 5′ đến 3′.
3. Ở một độ cao, bạn không thấy vạch trong làn nào cả. Điều gì có thể đã xảy ra ở đó?
4. Có người quên chữ G thường trong ống có chữ chặn của G. Làn này trông ra sao?
:::

## Nó đi được bao xa? {#sec:sqc-how-far}

Bao nhiêu chữ chặn thì vừa? Quá ít thì hầu như không chuỗi nào kết thúc ở chỗ bạn nhìn. Quá nhiều thì không chuỗi nào đi xa được. Hãy cho nó một con số. Gọi $p$ là xác suất để một chuỗi kết thúc ở một chữ, và lấy nó như nhau cho mọi chữ.

::: example ex:sqc-a-ladder-that-reaches (Một cái thang vươn được xa)
Một chuỗi đi qua một chữ với xác suất $1 - p$, và đi qua $n$ chữ với $(1 - p)^n$.

Với $p = 0{,}002$, tỉ lệ đi qua chữ thứ 100 là $0{,}998^{100} = 0{,}82$, và chữ thứ 500 thì $0{,}998^{500} = 0{,}37$ đi qua.

Với $p = 0{,}005$ thì là $0{,}995^{100} = 0{,}61$ và $0{,}995^{500} = 0{,}08$. Các nấc đầu của cái thang này đậm hơn, còn các nấc trên cao thì mờ dần.
:::

::: figure fig:sqc-how-far {fig=b3-13-how-far-it-reaches width=1}
Tỉ lệ các chuỗi còn dài ra. Tính cho hai xác suất dừng.
:::

Còn một giới hạn thứ hai, và nó không liên quan gì đến chữ chặn. Khối gel phải phân biệt $n$ với $n + 1$. Giữa 20 và 21 chữ, chênh lệch là năm phần trăm. Giữa 800 và 801 chữ, nó là một phần tám phần trăm. Các nấc cứ xích lại gần nhau, và cuối cùng chảy vào nhau. Vì thế các chữ trở nên kém sau chữ thứ 700 đến 900 [@wikipediasangersequencing2026]. 15 đến 40 chữ đầu tiên cũng kém.

## Bốn màu trong một làn {#sec:sqc-four-colours}

Bốn làn là thừa ba làn. Hãy treo lên mỗi loại chữ chặn một chất màu khác nhau. Khi đó cả bốn vào được *một* ống, và mỗi chuỗi kết thúc mang màu của chữ cuối cùng của nó. Người ta làm điều này năm 1987 [@prober1987]. Các chuỗi chạy qua một tấm lưới, đi ngang một cái đèn và một máy đo ánh sáng, chuỗi ngắn đi trước. Con mắt với cây thước đã thành một cái máy vẽ ra một đường cong.

::: figure fig:sqc-trace {fig=b3-13-trace-in-four-colours width=1}
Một đường ghi bốn màu, như một cái máy cho thấy. Tính cho trang này từ cùng văn bản với @fig:sqc-ladder. Các màu đại diện cho các chữ và không phải là màu của các chất màu.
:::

Trong @fig:sqc-trace, các đỉnh đầu tiên hẹp và đứng rời nhau. Các đỉnh cuối thì rộng và thấp, và chúng tựa vào nhau. Bạn thấy giới hạn của mục trước bằng chính mắt mình. Cách đọc này vẫn được dùng ở nơi người ta cần một chỗ duy nhất của một văn bản duy nhất, và muốn chắc chắn về nó [@wikipediasangersequencing2026].

Nó chắc đến mức nào? Mỗi đỉnh là lá phiếu của một đám đông chuỗi rất lớn. Một chuỗi mà polymerase đã chép sai ở đâu đó chỉ là một tiếng nói giữa nhiều tiếng nói, như trong @sec:pcr-copies-with-mistakes. Nhưng đám đông ấy phải là *một* đám đông. Khi trong ống có hai văn bản khác nhau một chữ, có hai đỉnh đứng ở cùng một chỗ. Hãy giữ điều này cho bài tập @exr:sqc-two-peaks.
