---
title: Trượt và phản chiếu
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/03-slide-and-mirror.md
source_hash: b46533e7
translator: agent:vi-2026-12
reviewed_by: ""
---

Phép quay, phép gương và bước: với một hình mẫu phẳng, danh sách đã đủ chưa? Hãy đi dọc một bãi biển, ngoái nhìn lại, và bạn thấy còn thiếu một phép.

## Dấu chân {#sec:wlp-footprints}

Bàn chân trái là ảnh trong gương của bàn chân phải. Vậy vệt dấu chân phía sau bạn có dáng dấp gì đó của một cái gương. Nhưng gương đặt dọc theo đường giữa của vệt thì không đưa vệt về như cũ. Nó sẽ đặt một bàn chân trái ngay bên cạnh mỗi bàn chân phải, cứ như bạn đã nhảy chụm hai chân. Vậy cái gì đưa nó về? Gương, rồi một phép đẩy dài bằng một bước chân (@fig:wlp-footprints).

::: figure fig:wlp-footprints {fig=f7-13-footprints-in-sand width=1}
Hai vệt dấu chân. Ở vệt trên, có người nhảy chụm hai chân; ở vệt dưới, có người đi bộ. Gương chỉ đưa được vệt trên về như cũ.
:::

::: definition def:wlp-glide (Phép trượt gương) {lean="none: một định nghĩa"}
**Phép trượt gương** là một phép gồm hai phần: một phép gương, và một phép đẩy dọc theo đường gương. Đường ấy gọi là đường trượt.
:::

::: figure fig:wlp-glide-parts {fig=f7-13-glide-is-not-two-moves width=1}
Một hình mẫu có phép trượt gương. Phép đẩy nửa bước không khớp, phép gương không khớp, còn cả hai gộp lại thì khớp.
:::

Hãy nhìn @fig:wlp-glide-parts. Phép đẩy nửa bước không khớp. Phép gương không khớp. Cả hai gộp lại thì khớp. Phép trượt gương là *một* phép, và bạn không được tháo rời nó. Bạn đã biết một trường hợp như thế: phép $S_4$ của methane gồm một phép quay và một phép gương, mà cả hai phần đều không phải là phép của methane (@sec:kal-s4).

Phải đẩy bao xa? Hãy làm phép trượt gương hai lần. Hai phép gương triệt tiêu nhau, còn hai phép đẩy cộng lại. Cái còn lại là một phép đẩy đơn thuần, nên nó phải là một bước của mạng. Vì vậy phép đẩy trong một phép trượt gương dài đúng *nửa* bước. Đó là lí do vì sao các vật riêng lẻ không có phép trượt gương. Làm hai lần với một phân tử là bạn đã dời nó khỏi chỗ của nó.

Một lời về cách đếm. Ở đâu có đường gương, bạn luôn thêm được cả một bước dọc theo nó, và đó cũng là một phép gương kèm một phép đẩy. Không ai gọi đó là đường trượt. Ta chỉ nói đến phép trượt gương ở nơi mà riêng phép gương thì không khớp.

::: misconception mis:wlp-glide-badly-drawn (Một cái gương vẽ hỏng)
**Ý nghĩ ấy:** "Hai nửa của hình mẫu không đứng đối nhau, vậy là có ai đó vẽ gương hỏng." Rất dễ nghĩ như vậy, vì mắt ta tìm gương trước tiên. **Sự thật:** Hãy thử bằng phép đẩy: nếu *mọi* mảnh đều lệch đi đúng một nửa bước như nhau thì chẳng có gì vẽ hỏng cả. Đó là một phép trượt gương (@sec:wlp-footprints). Nếu một hình mẫu trông gần như có gương mà lại có vẻ đang bước đi, hãy tìm một nửa bước. (Chúng tôi cũng không biết nghiên cứu nào về chỗ nhầm này.)
:::

## Mười bảy cái tên {#sec:wlp-key}

Bây giờ một hình mẫu phẳng có thể có bước, phép quay thuộc năm bậc, phép gương và phép trượt gương. Chúng đi với nhau được theo bao nhiêu cách? Bạn có thể sợ rằng danh sách không có điểm dừng. Có, và nó dừng sớm.

Mọi phép của một hình mẫu vô tận có mạng phẳng gộp lại là **nhóm phẳng** của nó. Ta nói hai hình mẫu có cùng một nhóm phẳng nếu từ các đường và các tâm của hình này, bạn làm ra được các đường và các tâm của hình kia bằng cách kéo dãn, kéo xiên và xoay, sao cho gương vẫn là gương và phép quay vẫn là phép quay. Kích thước của hình mẫu không quan trọng, và hoạ tiết cũng vậy.

::: proposition prop:wlp-key-of-seventeen (Mười bảy nhóm phẳng) {lean="none: được nêu ra, và không được chỉ ra trong chương này"}
Có đúng 17 nhóm phẳng. **Ở đây điều này chỉ được nêu ra, không được chỉ ra.** Năm 1891, Fedorov đã chỉ ra rằng danh sách ấy đầy đủ [@wikipediawallpapergroup2026]. Chương này chỉ ra được ít hơn: một chương trình dựng 17 nhóm từ các phép của chúng, và không có hai nhóm nào cho cùng những câu trả lời với các câu hỏi của cái khoá.
:::

::: figure fig:wlp-key {fig=f7-13-key-of-seventeen width=1}
Cái khoá. Bắt đầu ở bên trái với phép quay lớn nhất, rồi đi sang phải. Cuối mỗi đường là một cái tên.
:::

Cái khoá hỏi nhiều nhất là năm điều, và lúc nào cũng theo thứ tự này.

1. *Phép quay lớn nhất* của hình mẫu là gì: bậc 1, 2, 3, 4 hay 6?
2. Nó có đường *gương* không?
3. Các đường gương có chạy theo *hơn một hướng* không? (Chỉ cần hỏi khi phép quay lớn nhất có bậc 2.)
4. Có phải *tâm nào* của phép quay lớn nhất cũng nằm trên một đường gương không?
5. Có đường *trượt* nào không phải là đường gương không?

Không bao giờ bạn cần đến cả năm. Với bậc 6 thì chỉ hỏi thêm một câu là xong.

Các cái tên không lộn xộn như thoạt nhìn. Chữ đầu tiên là p, hoặc là c cho mạng có điểm giữa. Sau đó là phép quay lớn nhất. Chữ m chỉ gương, chữ g chỉ phép trượt gương; chữ thứ nhất nói về đường nằm ngang bước thứ nhất của ô, chữ thứ hai nói về một hướng khác. Số 1 chỉ để giữ chỗ trống. Vậy p2mg có phép quay nửa vòng, có gương theo một hướng và phép trượt gương theo hướng kia. Sách cũ viết tên ngắn hơn: pmm thay cho p2mm, cmm thay cho c2mm, p4m thay cho p4mm, p6m thay cho p6mm. Bạn sẽ gặp cả hai kiểu.

::: figure fig:wlp-names {fig=f7-13-seventeen-names width=1}
17 cái tên xếp theo phép quay lớn nhất, với tên ngắn màu xám. Lần lượt có 4, 5, 3, 3 và 2 tên.
:::

::: figure fig:wlp-seventeen {fig=f7-13-seventeen-in-one-page width=1}
Cả 17 nhóm phẳng với cùng một hoạ tiết là lá cờ. Cờ xanh dương đến từ phép quay và bước, cờ cam đến từ phép gương hoặc phép trượt gương. Một chương trình có các phép của từng nhóm đã đặt từng lá cờ.
:::

::: example ex:wlp-brick-wall (Một bức tường gạch)
*Hình mẫu.* Những viên gạch cùng cỡ nằm thành hàng, và mỗi hàng lệch nửa viên so với hàng dưới. Ta bỏ màu sắc và chỉ nhìn các đường viền.

*Phép quay lớn nhất.* Quay nửa vòng quanh điểm giữa của một viên gạch thì bức tường về như cũ. Quay một phần tư vòng thì không, vì các viên gạch sẽ dựng đứng lên. Vậy bậc là 2.

*Gương.* Đường thẳng đứng đi qua điểm giữa của một viên gạch là một đường gương. Ở hàng kế bên, nó đi qua mạch vữa, mà mạch này cũng nằm đúng giữa. Đường nằm ngang đi qua giữa một hàng cũng là đường gương. Vậy có gương, và theo hai hướng.

*Tâm nào cũng nằm trên một đường gương chứ?* Hãy thử điểm nằm chính giữa hai điểm giữa của một viên gạch và của viên láng giềng chéo với nó. Phép quay nửa vòng quanh điểm này đổi chỗ hai viên gạch, và bức tường khớp. Nhưng không đường gương nào đi qua đó. Vậy câu trả lời là không.

*Tên.* Cái khoá cho $c2mm$. Chữ c cho bạn biết mạng có điểm giữa: gạch của hàng kế tiếp nằm ngay trên điểm giữa của ô.

*Kiểm tra bằng mạng.* Các bước ngắn nhất của bức tường này đi từ một viên gạch đến một láng giềng ở hàng kế tiếp, một bước sang trái và một bước sang phải. Chúng dài bằng nhau, và với phần lớn các loại gạch thì góc giữa chúng không phải 60° cũng không phải 90°. Đó là mạng có điểm giữa trong bảng ở @sec:wlp-five-kinds.
:::

::: example ex:wlp-key-with-a-floor (Một tổ ong và một bàn cờ)
*Tổ ong.* Phép quay lớn nhất có bậc 6, quanh điểm giữa của mỗi ô. Có gương. Cái khoá không hỏi gì thêm: $p6mm$.

*Bàn cờ với hai màu của nó.* Phép quay một phần tư vòng quanh điểm giữa của một ô trắng đưa bàn cờ về như cũ. Quanh điểm giữa của một ô đen cũng vậy. Điểm nơi bốn ô gặp nhau chỉ có phép quay nửa vòng, vì quay một phần tư vòng sẽ đổi đen thành trắng. Phép quay lớn nhất có bậc 4. Có gương: các đường ngang và dọc đi qua giữa các ô, và các đường chéo của các ô. Tâm bậc 4 nào cũng nằm trên một đường như thế chứ? Đúng, cả giữa ô trắng lẫn giữa ô đen. Tên là $p4mm$.

*Một cái bẫy.* Đường thẳng đứng *giữa* hai cột ô không phải là đường gương, vì nó đặt đen lên trắng. Nếu bạn bỏ màu đi, nó trở thành đường gương. Cả hai trường hợp đều có tên $p4mm$, nhưng khi tính màu thì bước ngắn nhất đi theo đường chéo và dài gấp 1,414 lần. Hãy luôn nói rõ bạn có tính màu hay không.
:::

::: figure fig:wlp-maker {fig=f7-13-moving-pattern-maker width=1}
Một nét bút, và bốn nhóm phẳng làm ra gì từ nó. Các đường gương màu cam, các đường trượt màu xanh lá, và các tâm quay có dấu tô kín.
:::

Hãy dùng cái khoá theo chiều ngược lại, và nó trở thành một công cụ để làm ra hình mẫu. Vẽ một nét, chọn một cái tên, rồi để các phép của nhóm làm phần còn lại (@fig:wlp-maker). Cả bốn hình đều đến từ một nét ấy. Chúng trông khác nhau đến thế chỉ là do nhóm. Hãy thử với bút chì và giấy mỏng: chọn p2gg, và bạn sẽ ngạc nhiên khi thấy một nét trông chẳng ra gì lại trở nên sống động đến thế.

::: figure fig:wlp-check-bricks {fig=f7-13-check-brick-wall width=1}
Cho phần tự kiểm tra: ba cách xếp cùng một loại gạch.
:::

::: check chk:wlp-names
1. Gọi tên nhóm phẳng của từng bức tường trong @fig:wlp-check-bricks. Không tính màu.
2. Một hình mẫu có phép quay lớn nhất bậc 3, và có gương. Bạn tìm thấy một tâm bậc ba không nằm trên đường gương nào. Tên của nó là gì?
3. Vì sao không bông tuyết nào có phép trượt gương, dù tinh thể của nó có?
4. Trong 17 nhóm, những nhóm nào không có gương và cũng không có phép trượt gương?
:::
