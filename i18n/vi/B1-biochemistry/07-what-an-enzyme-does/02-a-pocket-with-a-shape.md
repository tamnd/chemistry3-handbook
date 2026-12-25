---
title: Một cái túi có hình dạng
source: content/B1-biochemistry/07-what-an-enzyme-does/02-a-pocket-with-a-shape.md
source_hash: 35900bd7
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần làm việc của một enzyme lớn đến đâu? Hãy đoán một tỉ lệ trước khi đọc tiếp. Phần lớn protein, một nửa, hay một phần mười?

## Đếm các hàng xóm {#sec:enz-count}

Bạn có thể trả lời câu này bằng một cấu trúc đã đo được. *Lysozyme* của lòng trắng trứng cắt các chuỗi đường dài trong thành của vi khuẩn. Bạn đã biết 129 amino acid của nó từ Chương 3 của tập này. Trong mục 1HEW của Ngân hàng dữ liệu protein (Protein Data Bank), một mẩu của chuỗi như thế nằm trong enzyme [@cheetham1992]. Mẩu ấy có ba đơn vị đường, cả ba cùng một loại, tên là GlcNAc. Đó là một vòng glucose có thêm một nhóm, $\ce{-NH-CO-CH3}$, ở một nguyên tử carbon.

Hãy lấy từng amino acid trong số 129 cái rồi hỏi: nó có nguyên tử nào cách một nguyên tử của mẩu đường chưa đến \qty{4}{Å} không? (Từ đây ta đo bằng Å, như người ta vẫn làm với các liên kết. $\qty{1}{nm} = \qty{10}{Å}$, và một liên kết C-C dài \qty{1.5}{Å}.) Một chương trình đã đếm. Câu trả lời là *mười một*. Tính cả những gì đến gần dưới \qty{5}{Å} thì có mười lăm. Vậy chín phần mười của chuỗi không bao giờ chạm vào cơ chất. Chúng giữ cho phần mười còn lại ở đúng chỗ.

::: figure fig:enz-pocket {fig=b1-07-contacts-in-a-pocket width=1 interactive=pocket-of-lysozyme}
Đơn vị đường thứ nhất trong túi của lysozyme, vẽ trên giấy, với các khoảng cách tính bằng Å lấy từ 1HEW. Đường chấm là liên kết hydrogen. Cung màu nâu là vòng phẳng của Trp 108, nằm áp vào nhóm $\ce{CH3}$. Trong bản đọc trên màn hình, bạn xoay được chính cái túi, có đủ cả ba đơn vị.
:::

Mười một amino acid ấy không đứng cạnh nhau trong chuỗi. Số của chúng là 56 đến 59, 62, 63, 73, 101, 103, 107 và 108. Trong chuỗi mở, chúng cách nhau đến 52 chỗ. *Cuộn gấp đưa chúng lại gần nhau.* Vì thế một enzyme mở ra thì ngừng làm việc, dù không một liên kết nào bị cắt.

::: definition def:enz-active-site (Trung tâm hoạt động) {lean="none: một định nghĩa"}
**Trung tâm hoạt động** của một enzyme là cái túi nơi cơ chất nằm và biến đổi, cùng với những nhóm của protein giữ cơ chất và những nhóm tham gia vào phản ứng. Đó là một phần nhỏ của enzyme.
:::

## Cái gì giữ mẩu đường? {#sec:enz-what-holds}

Bây giờ hãy xem từng chỗ tiếp xúc một (@fig:enz-pocket). Chúng đều là người quen cũ. Trong cái túi này không có gì mà bạn chưa gặp trong tập này.

- *Liên kết hydrogen.* N-H của nhóm thêm vào chỉ về phía một O của mạch chính ở vị trí 107, và khoảng cách từ N đến O là \qty{2.80}{Å}. C=O của chính nhóm ấy nhận một liên kết hydrogen từ N-H của mạch chính ở vị trí 59, ở khoảng cách \qty{2.84}{Å}. Hai nhóm OH của vòng nằm cách N-H của Trp 62 và của Trp 63 đúng \qty{2.91}{Å}.
- *Một bức tường như dầu.* Nhóm $\ce{CH3}$ của nhóm thêm vào nằm trong một góc lót bằng vòng phẳng của Trp 108. Ở đó không nguyên tử nào cho nó một liên kết hydrogen. Nó nằm đó vì nước không còn phải vây quanh nó nữa.
- *Các điện tích* cũng giữ được cơ chất, khi một dấu cộng trong túi nằm đối diện một dấu trừ trên vị khách. Mẩu đường này không có điện tích, nên túi của nó không dùng đến chúng để giữ.

Chỗ tiếp xúc nào cũng yếu. Một liên kết hydrogen trong nước chỉ đáng một phần nhỏ của con số 6 đến \qty{30}{kJ/mol}, vì trước khi vào túi, mẩu đường đã có bạn cặp ở trong nước. Nhưng có nhiều chỗ tiếp xúc, và chúng nằm *đúng chỗ, cùng một lúc*. Một phân tử có hình dạng khác chỉ tìm được một hai chỗ rồi lại đi.

Cái gì đã phải nhường chỗ? Nước. Trước đó nước lấp đầy túi, và nước nằm quanh mẩu đường. Bản ghi vẫn cho thấy 103 phân tử nước trên một phân tử protein này, và ba phân tử trong số đó chạm vào mẩu đường ở phía mở.

::: example ex:enz-lysozyme-site (Xa cái kéo)
Hai mạch bên của lysozyme làm việc cắt, Glu 35 và Asp 52 [@wikipedialysozyme2026]. Trong 1HEW, nguyên tử gần nhất của mẩu đường cách mạch bên của Glu 35 là \qty{5.9}{Å} và cách Asp 52 là \qty{4.0}{Å}. Chúng có làm được phần việc của mình trên mẩu đường này không?

*Lời giải.* Một proton nhảy dọc theo một liên kết hydrogen, và như thế nghĩa là chừng \qty{2.8}{Å} từ nguyên tử này đến nguyên tử kia. Cả hai khoảng cách đều lớn hơn. Vậy cả hai mạch bên đều không chạm vào mẩu đường, và *không có gì bị cắt*. Chính nhờ vậy mà người ta mới đo được cấu trúc này: một enzyme gặp cơ chất thật thì đã xong việc trước khi tia X đến. Ba đơn vị nằm bên cạnh nơi diễn ra việc cắt. Enzyme đang giữ một vị khách ở lại.

*Kiểm tra.* Một chuỗi thật trong thành vi khuẩn thì dài hơn. Nó sẽ đi tiếp qua đơn vị thứ nhất, vào giữa Asp 52 và Glu 35, hai mạch bên cách nhau \qty{6.3}{Å}. Mối nối bị cắt nằm ở đó, mỗi bên một mạch.
:::

Đây là một thói quen tốt với mọi hình vẽ của một trung tâm hoạt động. *Hãy hỏi ai đang ở trong túi.* Hầu như lúc nào đó cũng là một thứ không phản ứng, vì nếu nó phản ứng thì đã chẳng có hình.

## Tay này chứ không phải tay kia {#sec:enz-one-hand}

Ở Chương 3 bạn đã thấy protein chỉ được dựng từ một tay. Bây giờ bạn thấy điều gì theo sau đó. Một cái túi có đáy, và vị khách chỉ vào từ một phía. Một phân tử và ảnh của nó trong gương lúc nào cũng khớp được cả hai ở *hai* chỗ tiếp xúc. Đến chỗ thứ ba thì chúng chia tay nhau (@fig:enz-glove).

::: figure fig:enz-glove {fig=b1-07-hand-in-a-glove width=1}
Một cái túi có ba chỗ, và hai phân tử là ảnh của nhau trong gương. Phân tử bên trái gặp đủ cả ba. Phân tử bên phải gặp được hai chỗ bất kì, và khi đó nhóm thứ ba của nó nằm sai phía. Hình vẽ, không phải số đo.
:::

Trong một cái túi thật, chỗ không khớp ấy lớn đến đâu? Chúng tôi lấy mẩu đường của 1HEW và dựng ảnh trong gương của nó trên máy tính. Bốn nguyên tử của nó có bạn cặp cho một liên kết hydrogen. Chúng tôi đặt ba nguyên tử vào đúng chỗ của chúng. Khi đó nguyên tử thứ tư lệch ít nhất \qty{3.7}{Å}, dù chọn ba nguyên tử nào. Như thế là hơn cả chiều dài của một liên kết hydrogen. Một phân tử thật uốn được một chút, nên bạn đừng coi con số này là lời cuối cùng. Nhưng nó không uốn được nhiều đến thế.

Vì sao ở đây là chỗ thứ tư, mà không phải thứ ba? Trong máy tính không có cái đáy nào. Ảnh trong gương có thể đến từ phía sau, và từ đó nó với tới ba điểm bất kì. Điểm thứ tư mới chặn được nó. Trong một cái túi, cái đáy làm việc ấy, và ba chỗ là đủ.

Vậy một enzyme có thể chọn ra một tay từ một hỗn hợp cả hai tay, và nó có thể làm ra chỉ một tay từ một cơ chất không có tay. Một cái lọ thì không, vì mọi thứ trong lọ đều hợp với tay trái ngang như với tay phải. Bạn đã biết lí do từ Tập O1: muốn phân biệt hai tay thì phải có một bàn tay (@sec:mir-image).

## Ổ khoá, hay chiếc găng? {#sec:enz-glove}

Năm 1894, Emil Fischer so sánh enzyme và cơ chất của nó với ổ khoá và chìa khoá [@wikipediaenzyme2026]. Hình ảnh ấy giải thích vì sao một chìa chỉ mở một cửa. Suốt sáu mươi năm người ta chỉ có hình ảnh ấy. Rồi người ta gặp những trường hợp không khớp với nó. Một enzyme chuyển một nhóm sang phân tử đường, vì sao nó không chuyển nhóm ấy sang nước, vốn nhỏ hơn nhiều và có mặt khắp nơi? Ổ khoá nào vừa với đường thì nước cũng phải chui lọt.

Daniel Koshland đưa ra câu trả lời năm 1958 [@koshland1958]. Trước khi vị khách đến, cái túi chưa hoàn chỉnh. Nó mềm, và nó khép lại *quanh* đúng vị khách của mình (@fig:enz-closes). Chỉ khi túi đã khép thì các nhóm làm việc mới ở đúng chỗ. Nước quá nhỏ, không làm túi khép lại được.

::: definition def:enz-induced-fit (Sự khớp cảm ứng) {lean="none: một định nghĩa"}
Trong **sự khớp cảm ứng**, trung tâm hoạt động đổi hình dạng khi cơ chất đi vào. Chỉ đến lúc ấy, các nhóm giữ cơ chất và các nhóm tác động lên nó mới vào đúng chỗ của mình.
:::

::: figure fig:enz-closes {fig=b1-07-pocket-closes width=1}
Ba thời điểm. Túi mở và đầy nước. Cơ chất đi vào, và phần lớn nước đi ra. Hai nửa khép lại, và các nhóm làm việc (ngôi sao) đến gần mối nối sắp mở. Hình vẽ, không theo tỉ lệ.
:::

Một ví dụ hay là *hexokinase*, enzyme gắn một nhóm phosphate vào glucose. Hai nửa của nó khép lại trên phân tử đường như bàn tay nắm một đồng xu [@wikipediaenzyme2026]. Lysozyme cử động ít hơn nhiều. Mọi enzyme đều nằm đâu đó giữa ổ khoá và chiếc găng, và một chiếc găng vốn đã gần đúng hình dạng thì chính là một ổ khoá.

Đừng đòi hỏi ý này quá nhiều. Một cái túi khép lại cho biết phân tử *nào* phản ứng. Nó chưa cho biết *vì sao phân tử ấy phản ứng nhanh*. Một cái ví khép kín quanh một đồng xu, và đồng xu vẫn là đồng xu. Còn thiếu điều gì? Mục sau có câu trả lời.

::: check chk:a-pocket-with-a-shape
1. @fig:enz-check-fits có một cái túi với một góc như dầu, một chỗ cho liên kết hydrogen, và một điện tích âm. Trong bốn phân tử, phân tử nào gặp đủ cả ba?
2. Hai amino acid 35 và 52 của lysozyme cùng tác động lên một mối nối. Sao chúng làm được thế, khi trong chuỗi có mười sáu amino acid khác ở giữa?
3. Hai phân tử là ảnh của nhau trong gương. Một vị khách chỉ vào túi được từ một phía. Túi phải có ít nhất mấy chỗ tiếp xúc để phân biệt được hai phân tử?
4. Trong một cấu trúc, bạn thấy một enzyme có một phân tử ở trong túi. Vì sao phân tử ấy có lẽ *không* phải là cơ chất thật?
:::

::: figure fig:enz-check-fits {fig=b1-07-check-which-fits width=1}
Cho câu kiểm tra 1. Một cái túi và bốn phân tử, từ *a* đến *d*, ở pH 7,4.
:::
