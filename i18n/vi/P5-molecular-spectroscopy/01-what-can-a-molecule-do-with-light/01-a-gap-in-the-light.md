---
title: Một chỗ khuyết trong ánh sáng
source: content/P5-molecular-spectroscopy/01-what-can-a-molecule-do-with-light/01-a-gap-in-the-light.md
source_hash: d5ed21cc
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy phóng to một răng của chiếc lược. Hai bên răng, dải vẫn sáng. Ở giữa thì tối hơn, và chỗ chuyển từ sáng sang tối chỉ rộng bằng sợi tóc. Đâu đó trên đường đi qua ống, ánh sáng đã biến mất, nhưng chỉ mất đúng một loại ánh sáng.

Năng lượng không tự biến mất. Vậy bây giờ ai đang giữ nó?

## Bốn mươi đi ra {#sec:wlt-forty-come-out}

Hãy đếm photon thay vì nhìn độ sáng. Giả sử 100 photon của đúng loại này đi vào ống, và 40 đi ra. Ngay cạnh chỗ khuyết, 100 đi vào và 100 đi ra (@fig:wlt-where-the-light-went).

::: figure fig:wlt-where-the-light-went {fig=p5-01-where-the-light-went width=1}
Mỗi bên có mười photon đi vào. Ở trên, ánh sáng vừa khớp: sáu trong mười photon kết thúc trong một phân tử, và mỗi phân tử ấy có nhiều năng lượng hơn trước. Ở dưới, ánh sáng hơi khác một chút, và cả mười đi qua. Các con số là tự nghĩ ra.
:::

Không có gì chặn đường 60 photon ấy. Mỗi photon gặp một phân tử và kết thúc ở đó. Một photon là một gói, và gói thì được lấy trọn hoặc không được lấy (@law:lin-photon). Vậy bây giờ 60 phân tử có nhiều năng lượng hơn trước, mỗi phân tử hơn đúng một gói.

Gói ấy nằm ở đâu trong phân tử? Không phải trong một cái kho có thể đổ thêm mỗi lần một ít. Phân tử đang ở một *trạng thái* khác: nó quay nhanh hơn, hoặc dao động mạnh hơn, hoặc một electron của nó ở trong một đám mây khác. Các trạng thái của phân tử có năng lượng cố định, như các trạng thái của nguyên tử. Vì vậy phân tử chỉ lấy được gói nào đưa nó từ một trạng thái của mình sang một trạng thái khác.

::: figure fig:wlt-three-views-of-a-missing-line {fig=p5-01-three-views-of-a-missing-line width=1}
Một chỗ khuyết với ba cách nhìn. Trái: máy thấy gì. Giữa: một phân tử trước và sau. Phải: hai trạng thái của phân tử, vẽ thành hai mức, và một mũi tên. Chỗ khuyết không phải là một trong hai mức. Nó thuộc về mũi tên.
:::

::: definition def:wlt-absorption-line (Vạch hấp thụ) {lean="none: một định nghĩa"}
*Vạch hấp thụ* là một chỗ hẹp trong phổ, nơi thiếu ánh sáng vì các phân tử đã lấy nó. Mỗi photon bị thiếu đã đưa một phân tử từ một trạng thái dưới lên một trạng thái trên. Một hàng vạch thuộc về nhau gọi là một *dải*.
:::

Từ *vạch* đã có từ lâu. Nó đến từ những chiếc máy có một khe hẹp, trong đó mỗi màu vẽ ra một ảnh của khe. Ngày nay bạn vẫn gặp từ ấy, cả khi máy vẽ một đường cong và cái "vạch" là một thung lũng hẹp.

::: law law:wlt-energy-must-fit (Gói phải khớp) {evidence=xp:wlt-comb-of-1960 lean="none: một định luật của tự nhiên"}
Một phân tử chỉ lấy một photon khi năng lượng của photon bằng hiệu năng lượng của hai trạng thái của nó:
$$ h\nu = E_\mathrm{upper} - E_\mathrm{lower}. $$ {#eq:wlt-fit}
Trước đó phân tử phải ở trạng thái dưới.
:::

Đây là định luật của những ngọn đèn trong Tập P1 (@eq:lin-jump), đọc từ phía bên kia. Ở đó nguyên tử rơi xuống và cho ra một photon. Ở đây phân tử leo lên và lấy một photon.

Câu cuối của định luật trông vô hại, nhưng nó làm được rất nhiều việc. Một trạng thái không có phân tử nào ở thì không cho vạch nào, dù ánh sáng có thế nào. Vậy các chỗ khuyết cho bạn biết các phân tử ở trạng thái nào *trước khi* ánh sáng đến. Trong Chương 13, điều này biến một phổ thành nhiệt kế.

Và định luật hứa ít hơn ta tưởng. Nó nói "chỉ khi". Một photon có thể khớp hoàn toàn mà vẫn đi qua, vì ánh sáng còn hỏi phân tử một câu thứ hai. Câu hỏi ấy là Chương 2.

## Một vạch không phải là một mức {#sec:wlt-not-a-level}

Hãy nhìn lại phần bên phải của @fig:wlt-three-views-of-a-missing-line. Trong đó có hai mức và một mũi tên. Vạch trong phổ là mũi tên. Hãy dời cả hai mức lên cùng một khoảng: mũi tên giữ nguyên độ dài, và vạch ở nguyên chỗ cũ.

::: figure fig:wlt-line-is-a-difference {fig=p5-01-line-is-a-difference width=1 interactive=p5-line-is-a-difference}
Ba phân tử trên giấy. Từ phân tử thứ nhất sang thứ hai, chỉ mức dưới dời chỗ, và vạch đã dời theo. Từ phân tử thứ hai sang thứ ba, cả hai mức dời cùng một khoảng, và vạch đứng yên. Các năng lượng là tự nghĩ ra.
:::

Vậy một phổ không bao giờ cho bạn thấy một mức. Nó cho thấy khoảng cách giữa các mức, tất cả trộn lẫn trên một trục. Một phân tử có mười trạng thái có thể có đến $10 \times 9/2 = 45$ khoảng cách, tức là đến 45 vạch. Việc của tập sách này là đi ngược lại: từ một đống khoảng cách tìm ra cái thang có những khoảng cách ấy.

Từ đó suy ra thêm một điều. Hai mũi tên ở hai độ cao khác nhau có thể dài bằng nhau. Khi ấy hai cặp trạng thái khác nhau vẽ ra một vạch, và chỉ nhìn vạch ấy thì không ai nói được nó là của cặp nào.

::: figure fig:wlt-check-which-arrow {fig=p5-01-check-which-arrow width=1}
Dùng cho câu hỏi 1. Bốn trạng thái của một phân tử và bốn mũi tên. Các con số là năng lượng tính bằng số sóng trong mỗi xentimét, một đơn vị mà mục sau giải thích.
:::

## "Đúng" là đúng đến đâu? {#sec:wlt-how-exact}

Một photon có hơi nhiều năng lượng thì có được không, nếu phân tử lấy phần nó cần và để lại phần thừa? Không được. Ở đây không gói nào bị cắt ra. Còn một photon gần đủ năng lượng thì sao? Cũng không được. Người ta đã tìm thấy cả hai ý nghĩ này ở những sinh viên được hỏi về nguyên tử và ánh sáng [@savallalemany2016]. Chiếc lược trả lời cho cả hai. Nếu thừa năng lượng mà cũng được thì cả dải ở một bên chỗ khuyết đầu tiên sẽ tối đen.

Nhưng không vạch nào mỏng vô hạn. Vạch nào cũng có một bề rộng nhỏ, vì các phân tử chuyển động, gặp nhau, và không ở mãi trong một trạng thái. Với carbon monoxide ở dạng khí loãng, bề rộng ấy khoảng 0,005 trên một thang mà vạch kế tiếp cách đó 4. Chương 10 nói về bề rộng này. Từ đây đến đó, một vạch là một vị trí.

## Chiếc lược, đo thật {#sec:wlt-comb-measured}

::: experiment xp:wlt-comb-of-1960 (Bốn mươi tám chỗ khuyết)
Năm 1960, bốn người ở Cục Tiêu chuẩn Quốc gia (National Bureau of Standards) của Hoa Kỳ công bố vị trí các chỗ khuyết của nhiều chất khí [@plyler1960]. Họ muốn có một cây thước: các phòng thí nghiệm khác có thể nhìn vào một chất khí và dùng nó để kiểm tra thang đo trên máy của mình. Với carbon monoxide, bảng của họ có 48 vạch, từ 2022,90 đến 2238,96 sóng trong mỗi xentimét. Các vị trí chính xác đến vài phần trăm của một đơn vị. Đó là một phần một trăm nghìn.
:::

::: figure fig:wlt-co-line-by-line {fig=p5-01-co-line-by-line width=1}
Carbon monoxide, đo thật. Đường cong ở trên là một trong bốn dải do ngòi bút của máy vẽ, được đồ lại từ trang in. Chỗ nào thiếu ánh sáng thì ngòi bút đi xuống. Các vạch dấu màu cam ở dưới là đủ 48 vạch của bảng. Chín vạch dấu màu xám là những răng mà bảng bỏ qua, và vị trí của chúng là tính ra. Bản báo cáo không in thang cho độ sâu, vì vậy chỉ đọc vị trí thôi. Số liệu: [@plyler1960].
:::

Hãy dành một phút yên tĩnh cho @fig:wlt-co-line-by-line. Các chỗ khuyết cách nhau gần đều, khoảng 4. *Gần* đều thôi: bên trái chúng cách nhau xa hơn bên phải một chút. Ở giữa, gần 2143, thiếu một răng. Có chỗ khuyết sâu, có chỗ nông, và những chỗ sâu nhất không nằm ở giữa. Giữa những răng lớn của dải, bạn thấy những răng nhỏ, và chúng có chiếc lược riêng.

Không điều nào trong số này là nhiễu. Khoảng cách giữa các răng cho biết độ dài của liên kết, và Chương 3 đọc nó. Cái răng bị thiếu và sự thay đổi chậm của khoảng cách là chuyện của Chương 5. Độ sâu kể về nhiệt độ. Chiếc lược nhỏ đến từ những phân tử có một nguyên tử nặng hơn một chút. Cả một tập sách nằm trong một dải này.

::: check chk:a-gap-in-the-light
1. Trong bốn mũi tên của @fig:wlt-check-which-arrow, mũi tên nào cho vạch tối ở 2000? Có phải chỉ một mũi tên không?
2. Có người nói: "Phân tử có một mức ở 2172,76." Câu này sai ở đâu, và vạch ấy nói gì?
3. Một chất khí chỉ có ba trạng thái. Nó có thể có nhiều nhất bao nhiêu vạch hấp thụ? Vì lí do gì mà bạn có thể thấy ít hơn?
4. Trong một chất khí lạnh, vài vạch mà khí ấm có thì không thấy đâu. Định luật @law:wlt-energy-must-fit có một câu nói vì sao. Câu nào?
:::
