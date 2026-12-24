---
title: Sơ đồ công nghệ
source: content/T1-chemical-engineering-principles/01-reading-a-plant/02-the-flow-sheet.md
source_hash: 8d344b0b
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chiếc hộp là một từ. Một nhà máy là cả một câu, và câu thì cần ngữ pháp. Ngữ pháp này có ba phần: hộp, mũi tên và con số.

::: definition def:pla-flow-sheet (Sơ đồ công nghệ) {lean="none: định nghĩa một kiểu bản vẽ, không có gì để chứng minh"}
**Sơ đồ công nghệ** là bản vẽ của một nhà máy, trong đó mỗi hộp là một bước có một động từ, và mỗi mũi tên là một thứ đi từ chỗ này đến chỗ khác. Nó cho thấy cái gì nối với cái gì. Nó không cho thấy các thứ đứng ở đâu.
:::

::: definition def:pla-stream (Dòng) {lean="none: một định nghĩa, không có gì để chứng minh"}
*Dòng* là thứ đi theo một mũi tên. Nó có một chỗ bắt đầu và một chỗ kết thúc, và mỗi chỗ ấy là một hộp hoặc là thế giới bên ngoài. Nó có một con số, và có thêm một cái tên khi cái tên giúp ích.
:::

Dòng không phải là ống. Dòng có thể là nước mía trong ống, mía trên băng tải, đường trên xe tải, hay hơi nước bay lên trời. Con số của dòng nằm trong một hình thoi nhỏ trên mũi tên. Các số bắt đầu từ thứ đi vào đầu tiên và kết thúc ở thứ đi ra sau cùng.

::: figure fig:pla-parts-of-a-flow-sheet {fig=t1-01-parts-of-a-flow-sheet width=1}
Các phần của một sơ đồ công nghệ và tên của chúng. Cái bảng dưới hình vẽ có một cột cho mỗi hình thoi.
:::

Bốn thói quen làm cho người khác dễ đọc sơ đồ của bạn (@fig:pla-parts-of-a-flow-sheet):

- Con đường chính đi từ trái sang phải. Đó là đường từ nguyên liệu đến sản phẩm.
- Thứ quay lại thì chạy vòng phía trên, ngược chiều con đường chính.
- Thứ đi hẳn ra ngoài thì đi lên hoặc đi xuống.
- Mũi tên nào cũng bắt đầu ở một chỗ và kết thúc ở một chỗ. Nếu một đầu nằm ở thế giới bên ngoài thì ở đó có ghi một chữ.

Cái bảng dưới sơ đồ là một phần của sơ đồ. Nó có một cột cho mỗi dòng, một hàng cho mỗi chất, và tổng nằm ở hàng cuối.

## Từ hình vẽ ra bảng {#sec:pla-table-from-a-drawing}

::: example ex:pla-syrup (Cái bảng của nồi cô đặc)
*Câu hỏi.* 1000 kg nước mía đi vào nồi cô đặc ở @fig:pla-three-views-evaporator, trong đó 15,0 phần trăm là đường. Phần còn lại là nước. Si-rô đi ra có 65,0 phần trăm đường. Mũi tên thứ ba là hơi nước, và không có đường nào đi theo hơi nước. Hãy điền vào bảng. Mọi con số ở đây đều là số tròn do chúng tôi đặt ra.

*Cột 1, nước mía.* Lượng đường là
$$ \qty{0.150}{} \times \qty{1000}{kg} = \qty{150}{kg} , $$
và 850 kg còn lại là nước.

*Cột 3, si-rô.* Đường chỉ có một lối ra này. Vậy cả 150 kg đường đều nằm trong si-rô, và chúng chiếm 65,0 phần trăm khối lượng của nó. Toàn bộ si-rô là
$$ \frac{\qty{150}{kg}}{\qty{0.650}{}} = \qty{230.8}{kg} , $$
và trong đó có 80,8 kg nước.

*Cột 2, hơi nước.* Đó là phần nước còn lại:
$$ \qty{850}{kg} - \qty{80.8}{kg} = \qty{769.2}{kg} . $$

| Chất | 1 nước mía, kg | 2 hơi nước, kg | 3 si-rô, kg |
| ---------- | ---: | ---: | ---: |
| đường | 150,0 | 0 | 150,0 |
| nước | 850,0 | 769,2 | 80,8 |
| *tổng* | 1000,0 | 769,2 | 230,8 |

*Nhìn lại.* Hàng tổng cho ta thêm một phép kiểm tra: $769{,}2 + 230{,}8 = 1000{,}0$. Hơn ba phần tư chỗ nước mía đã bay vào không khí. Một nhà máy đường, phần lớn, là một cỗ máy để đuổi nước đi.
:::

Bạn có thấy con số nào đã mở được ổ khoá không? Đó là đường. Nó đi vào theo một mũi tên và đi ra theo một mũi tên, nên ta biết ngay trong si-rô có bao nhiêu. Khi gặp một sơ đồ mới, hãy tìm một chất cũng đi như vậy.

## Từ lời văn ra hình vẽ {#sec:pla-drawing-from-a-text}

Nhà máy thường được tả bằng lời. Việc của bạn là biến lời thành sơ đồ. Hãy đi từng câu một, và đừng vẽ nhiều hơn điều mà câu ấy nói.

::: example ex:pla-text-to-drawing (Nhà máy nước với bảy dòng)
*Bài văn.* "Nước lấy từ sông. Trong bể thứ nhất, người ta khuấy vào một lượng nhỏ dung dịch muối, làm cho những hạt sét mịn dính lại với nhau thành bông cặn. Nước đục chảy tiếp vào một bể rộng và lặng. Ở đó các bông cặn chìm xuống, và được rút ra ở đáy thành bùn. Nước ở trên đi qua một lớp cát, và lớp cát giữ lại những bông cặn cuối cùng. Thỉnh thoảng người ta rửa chúng ra khỏi cát. Nước trong chảy về thành phố."

*Trước hết, gạch chân các động từ.* Khuấy vào, chìm xuống, giữ lại. Vậy là ba hộp: *trộn*, *lắng*, *lọc*.

*Rồi đến các đầu mút.* Cái gì từ bên ngoài đến? Nước sông và dung dịch muối. Cái gì ra bên ngoài? Bùn, bông cặn từ bể lọc, và nước trong. Vậy là năm dòng có một đầu ở thế giới bên ngoài.

*Rồi đến những gì nối các hộp.* Nước đục đi từ hộp thứ nhất sang hộp thứ hai, và nước đã lắng đi từ hộp thứ hai sang hộp thứ ba. Thêm hai dòng nữa.

*Bây giờ đánh số.* 1 nước sông, 2 dung dịch muối, 3 nước đục, 4 bùn, 5 nước đã lắng, 6 bông cặn rửa ra, 7 nước trong. Sơ đồ đã xong (@fig:pla-text-to-drawing).

*Nhìn lại.* Hãy đọc to hình vẽ lên, không nhìn vào bài văn. "Một và hai trộn lại thành ba. Ba lắng thành bốn và năm." Nếu lời bạn đọc kể lại đúng câu chuyện thì sơ đồ tốt. Còn một điều có thể bạn thấy thiếu: nhà máy nước thật còn xử lí nước thêm một bước nữa rồi mới đưa đi. Bài văn không nói tới, nên hình vẽ cũng không có.
:::

::: figure fig:pla-text-to-drawing {fig=t1-01-text-to-drawing width=1 interactive=pla-text-to-drawing}
Bài văn về nhà máy nước rút lại còn bốn câu ngắn, cùng với sơ đồ của nó. Trong bản chuyển động, mỗi bước lấy một câu rồi vẽ điều câu ấy nói.
:::

Các bước của nhà máy nước này là những bước thường dùng cho nước lấy từ sông: tạo bông cặn, lắng, lọc, rồi thêm một bước xử lí cuối cùng [@wikipediawaterpurification2026].

## Một sơ đồ tốt và một sơ đồ dở {#sec:pla-good-and-bad}

Một hình vẽ có thể gọn gàng mà vẫn sai. @fig:pla-good-and-bad-sheet vẽ cùng một nhà máy nước hai lần.

::: figure fig:pla-good-and-bad-sheet {fig=t1-01-good-and-bad-sheet width=1}
Cùng một nhà máy nước, ở trên vẽ dở và ở dưới vẽ tốt. Hãy tìm ra ba lỗi rồi mới đọc tiếp.
:::

Ở hình trên, một mũi tên rời bể lặng rồi kết thúc lơ lửng, chẳng tới đâu. Nó là bùn, hay có người đã quên một hộp? Không ai biết được. Có hai dòng cùng mang số 3, nên một cái bảng có cột "3" sẽ vô dụng. Và có một hộp ghi "bể 2". Đó là tên của một đồ vật, và nó che mất chuyện xảy ra ở đó.

Có một phép thử tìm ra phần lớn lỗi chỉ trong một phút. Đặt ngón tay lên từng hộp và hỏi ba câu. Có gì đi vào không? Có gì đi ra không? Mọi thứ đi vào có ra được hết không? Câu cuối là câu hay nhất. Nếu muối đi vào một hộp mà không mũi tên đi ra nào mang được muối, thì hoặc là sơ đồ sai, hoặc là hộp ấy cứ đầy muối lên mãi.

::: figure fig:pla-check-find-the-fault {fig=t1-01-check-find-the-fault width=1}
Dùng cho câu 1 dưới đây. Ba sơ đồ của ba nhà máy nhỏ, mỗi sơ đồ có một lỗi.
:::

::: check chk:pla-flow-sheet
1. Mỗi sơ đồ trong @fig:pla-check-find-the-fault có một lỗi. Hãy tìm lỗi ấy và sửa bằng một nét vẽ hoặc một chữ.
2. Trong @ex:pla-syrup, bảng sẽ thay đổi thế nào nếu có 2000 kg nước mía? Bạn có làm được mà không phải tính lại từ đầu không?
3. Bài văn nói "thỉnh thoảng người ta rửa chúng ra khỏi cát". Câu này cho ta dòng nào, và để làm việc ấy thì phải có gì đi vào mà bài văn không nói?
4. Một người bạn vẽ con sông ở bên phải và thành phố ở bên trái. Sơ đồ ấy có sai không?
:::
