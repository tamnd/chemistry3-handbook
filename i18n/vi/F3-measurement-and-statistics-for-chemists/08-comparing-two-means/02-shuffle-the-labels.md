---
title: Tráo các nhãn
source: content/F3-measurement-and-statistics-for-chemists/08-comparing-two-means/02-shuffle-the-labels.md
source_hash: a955adfb
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy viết mười lăm lần cân lên mười lăm lá bài rồi tráo đều. Bây giờ chia ra bảy lá và gọi chúng là "không khí". Tám lá còn lại là "hợp chất". Hãy tính chênh lệch giữa hai trung bình. @fig:two-cards-with-weights cho thấy một lần chia như thế, và chênh lệch của nó chưa bằng một phần mười chênh lệch thật.

::: figure fig:two-cards-with-weights {fig=f3-08-cards-with-weights width=1}
Mười lăm lần nạp khí dưới dạng lá bài, tính bằng miligam trên mức 2,29 g. Trên: các nhãn trong danh sách của Lord Rayleigh. Dưới: một lần chia may rủi (mô phỏng), với bảy lá được gọi là "không khí". Màu của lá bài cho biết khí trong đó từ đâu ra. Dữ liệu: [@rayleigh1894].
:::

Người chia bài không biết gì về nitơ, nên chênh lệch của một lần chia là do may rủi chứ không do gì khác. Nếu nguồn của khí không ảnh hưởng gì đến khối lượng thì các nhãn trong danh sách cũng chẳng hơn gì các nhãn của người chia bài. Từ đó ta có một phép thử không cần công thức. Hãy đi qua mọi cách chia có thể có, và đếm xem bao nhiêu cách cho chênh lệch lớn bằng chênh lệch thật.

## Sáu cách {#sec:two-six-ways}

Hãy bắt đầu với một trường hợp bạn có thể viết hết ra. Bốn lần nạp cuối từ hợp chất gồm hai lần từ dinitrogen monoxide và hai lần từ ammonium nitrite. Dinitrogen monoxide cho nhiều hơn trung bình 0,36 mg. Hai hợp chất có khác nhau không?

Bốn lá bài có thể chia thành hai và hai theo sáu cách, và @fig:two-six-ways có đủ cả sáu. Cách thật là hàng thứ hai từ trên xuống. Chênh lệch của nó là 0,36 mg. Có một cách chia cho chênh lệch lớn hơn về cùng phía, và hai cách về phía bên kia cho chênh lệch lớn bằng hoặc hơn. Vậy nếu bạn không hỏi về phía nào thì bốn trong sáu cách cho chênh lệch 0,36 mg trở lên. Một chênh lệch mà may rủi tạo ra trong bốn trên sáu trường hợp không cho bạn biết điều gì.

::: figure fig:two-six-ways {fig=f3-08-six-ways width=0.9}
Tất cả sáu cách gọi hai trong bốn lần nạp là "dinitrogen monoxide", và hai lần còn lại là "ammonium nitrite" (nitrite). Các con số là miligam trên mức 2,298 g, và thanh ngang là chênh lệch giữa hai trung bình. Hàng có khung là hàng thật. Dữ liệu: [@rayleigh1894].
:::

Với cách đếm này, hai hợp chất ấy không thể nào tỏ ra khác nhau, dù chúng cách nhau bao xa. Tốt nhất là hai lá nặng nhất nằm về một bên. Đó là một trong sáu cách, và cách ngược lại có cùng độ lớn, nên may rủi làm được điều đó trong hai trên sáu trường hợp. Với ba số đọc ở mỗi nhóm thì là hai trên 20, và với bốn thì là hai trên 70 (@fig:two-smallest-chance). Ai đo mỗi mẫu hai lần thì đã thua phép thử này từ trước khi bắt tay vào việc.

::: figure fig:two-smallest-chance {fig=f3-08-smallest-chance width=0.8}
Khả năng nhỏ nhất mà phép đếm có thể cho, với hai nhóm bằng nhau. Dưới đường kẻ ở 5 phần trăm là những kế hoạch có từ bốn số đọc trở lên ở mỗi nhóm.
:::

## Tất cả các cách {#sec:two-all-the-ways}

Với mười lăm lần nạp thì không ai viết hết các cách ra. Ta đếm chúng trước, rồi máy tính đi qua từng cách.

::: derivation der:two-count (Một cách trong 6435) {lean="none: một phép đếm số cách chọn; bước cuối so sánh các con số trong một tệp dữ liệu, chương trình của tệp ấy kiểm tra điều này"}
1. Lá thứ nhất của "không khí" có 15 lựa chọn, lá thứ hai có 14, và lá thứ bảy có 9. Vậy có $15 \cdot 14 \cdot 13 \cdot 12 \cdot 11 \cdot 10 \cdot 9 = 32\,432\,400$ dãy gồm bảy lá.
2. Thứ tự bên trong bảy lá không quan trọng. Bảy lá có thể xếp theo $7 \cdot 6 \cdot 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 5040$ thứ tự. Vậy có $32\,432\,400/5040 = 6435$ bộ bảy lá khác nhau.
3. Nếu nguồn của khí không ảnh hưởng gì thì bộ nào cũng có khả năng như nhau.
4. Bảy lần nạp từ không khí là bảy lần nặng nhất trong tất cả. Vậy không bộ nào khác cho chênh lệch lớn đến 0,0106 g. Bộ gồm bảy lá nhẹ nhất cho chênh lệch lớn nhất về phía bên kia, và nó là 0,0099 g.
5. Khả năng có một chênh lệch 0,0106 g trở lên, về phía nào cũng tính, là một trên 6435. Tức 0,00016, hay 0,016 phần trăm.
:::

@fig:two-all-6435-ways có chênh lệch của tất cả các bộ. Hai phần ba trong số đó nằm trong phạm vi 0,0029 g kể từ số không. Chỉ 23 trong 6435 bộ đạt đến 0,0080 g. Chênh lệch thật đứng tận ngoài cùng, gần nó không có ai.

::: figure fig:two-all-6435-ways {fig=f3-08-all-6435-ways width=1 interactive=gap-or-more}
Chênh lệch của tất cả 6435 cách gọi bảy trong mười lăm lần nạp là "không khí". Mỗi cột đếm số cách trong một bước 0,0005 g. Mũi tên chỉ cách duy nhất ứng với danh sách của Lord Rayleigh. Dữ liệu: [@rayleigh1894].
:::

Thật khó hình dung một trên 6435. @fig:two-one-in-6435 có một ô vuông nhỏ cho mỗi bộ.

::: figure fig:two-one-in-6435 {fig=f3-08-one-in-6435 width=0.75}
Có 6435 ô vuông nhỏ, mỗi ô cho một cách chia. Mũi tên chỉ danh sách thật.
:::

Con số này có tên, và bạn gặp nó trong gần như mọi bài báo so sánh hai thứ với nhau.

::: definition def:two-p-value (Giá trị P) {lean="none: một định nghĩa bằng lời, không có gì để chứng minh"}
**Giá trị P** của một chênh lệch là khả năng có được một chênh lệch lớn ít nhất bằng thế, về phía nào cũng tính, nếu nhãn của các số đọc không tạo ra khác biệt nào.
:::

Từ quan trọng nhất của định nghĩa là "nếu". Bạn xuất phát từ một thế giới trong đó hai nhóm như nhau, và hỏi thế giới ấy có hay cho bạn thấy một chênh lệch như vậy không. Một giá trị $P$ nhỏ nói: trong thế giới đó, kết quả của tôi sẽ hiếm. Vậy $P$ là một điều nói về các lá bài. Nó không phải là khả năng để hai thứ khí như nhau, vì phép đếm đã coi điều đó là cho sẵn ngay từ dòng đầu. Cả @sec:what-the-chance-does-not-say bàn về điểm này.

## Phép tráo coi điều gì là sẵn có {#sec:two-what-shuffle-takes}

Phép đếm đúng nếu mỗi số đọc có thể đã mang nhãn kia. Trong phòng thí nghiệm, có thứ làm hỏng điều đó, và ngày đo là thứ phải xem trước tiên. Giả sử Rayleigh đã cân mọi khí từ hợp chất vào tháng 12 và mọi khí từ không khí vào tháng 1, còn cái cân thì mỗi tuần hiện cao thêm một ít. Khi đó các lá bài sẽ cho cùng giá trị $P$ nhỏ, mà chênh lệch lại thuộc về cái cân.

Ông đã không làm như thế. @fig:two-fillings-by-date xếp mười lăm lần nạp ấy theo ngày. Ông đi từ hợp chất sang không khí, trở về hợp chất, rồi lại sang không khí. Mỗi lần ông đổi nguồn, khối lượng nhảy theo, và mỗi lần ông trở lại, nó cũng trở lại. Không sự thay đổi chậm nào của cái cân làm được như vậy.

::: figure fig:two-fillings-by-date {fig=f3-08-fillings-by-date width=1}
Mười lăm lần nạp theo ngày cân. Khối lượng đi theo nguồn, lên rồi xuống rồi lại lên. Trong những ngày đầu tháng 1, ông cân khí đã cho tia lửa điện đi qua; phần này không có trong hình. Dữ liệu: [@rayleigh1894].
:::

Tốt hơn nữa là rút thăm thứ tự trước khi bắt đầu. Khi đó phép tráo không còn là một câu chuyện bạn kể về các số đọc của mình. Nó là việc bạn đã làm (@ex:tru-order).

Còn một điều nữa được coi là sẵn có. Các lá bài thử toàn bộ cái nhãn chứ không chỉ thử trung bình. Hai nguồn còn khác nhau về độ phân tán, mười lần, như bạn đã thấy ở @sec:two-what-u-leaves-out. Với quả cầu thì điều này không quan trọng, vì không bộ nào đến gần bộ thật. Với một chênh lệch nhỏ hơn, bạn nên so sánh các trung bình bằng một phép thử cho mỗi nhóm có độ phân tán riêng, và nó sẽ đến ở @sec:two-groups.

::: check chk:shuffle-the-labels
1. Mỗi nhóm có ba số đọc. Có thể chia nhãn theo bao nhiêu cách? Giá trị $P$ nhỏ nhất là bao nhiêu, với chênh lệch về phía nào cũng tính?
2. Các cột của @fig:two-all-6435-ways đứng thành từng đống. Mỗi đống có gì chung? Hãy đếm xem trong bảy lá có bao nhiêu lá thật sự là lần nạp từ không khí.
3. "$P$ bằng 0,00016, vậy khả năng để hai thứ khí nặng như nhau là 0,016 phần trăm." Người viết đã quên từ nào của định nghĩa?
4. Năm mẫu của một thứ bột mì được phân tích vào thứ Hai và năm mẫu của một thứ khác vào thứ Ba. Năm kết quả của thứ Ba là năm kết quả cao nhất, nên $P$ bằng hai trên 252. Còn điều gì khác có thể đã tạo ra chênh lệch?
:::

Mười lăm lá bài cần 6435 lần chia, còn hai mươi lá thành hai nhóm mười thì cần 184 756. Ngày nay máy tính làm việc đó trong một cái chớp mắt. Năm 1908 không ai có máy tính, và một nhà hoá học trong xưởng bia cần câu trả lời từ một nhúm mẫu. Ông đã tìm ra một con đường không phải đi qua các lần chia.
