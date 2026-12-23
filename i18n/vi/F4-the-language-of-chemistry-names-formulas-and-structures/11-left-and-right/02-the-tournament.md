---
title: Giải đấu
source: content/F4-the-language-of-chemistry-names-formulas-and-structures/11-left-and-right/02-the-tournament.md
source_hash: 8e108a24
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn gọi điện cho một người bạn hay dựng mô hình. "Lấy một nguyên tử carbon có $\ce{H}$, $\ce{CH3}$, $\ce{NH2}$ và $\ce{COOH}$. Cho $\ce{H}$ ra phía sau. Ba nhóm kia đi theo chiều kim đồng hồ." Bạn ấy hỏi lại ngay: đi từ nhóm nào sang nhóm nào? Bạn phải nói ra thứ tự của ba nhóm. Nếu bạn nói $\ce{NH2}$, $\ce{COOH}$, $\ce{CH3}$ thì xong việc. Nếu không, mỗi người có thể nghĩ đến một thứ tự khác, và hai mô hình khác nhau ra đời.

Vậy từ dùng cho tay cần có một thứ tự của bốn nhóm mà ai cũng tìm ra được như nhau. Nó phải dùng được cho mọi nhóm mà nhà hoá học có thể gặp, kể cả những nhóm chưa ai làm ra. Vì thế một danh sách các nhóm là không đủ. Phải có một quy tắc.

Quy tắc dùng ngày nay do Robert Cahn, Christopher Ingold và Vladimir Prelog xây dựng, và bài báo năm 1966 của họ là nguồn chính của nó [@cahn1966]. Nó mang tên quy tắc CIP, theo các chữ đầu của ba họ. Nó nhìn vào một tính chất duy nhất của nguyên tử, là số hiệu nguyên tử. @fig:han-steps cho thấy những nguyên tử bạn hay gặp nhất.

::: figure fig:han-steps {fig=f4-11-rank-by-number width=1}
Các nguyên tử xếp theo số hiệu nguyên tử. Hydrogen đứng dưới tất cả.
:::

## Từng vòng đấu {#sec:han-rounds}

Hãy coi tâm là chính giữa của một tấm bia, như trong @fig:han-spheres. Bốn nguyên tử gắn vào tâm nằm trên vòng tròn thứ nhất. Các nguyên tử gắn vào bốn nguyên tử ấy nằm trên vòng tròn thứ hai, và cứ thế. Trong tiếng Anh, các nhà hoá học gọi những vòng tròn này là *sphere*, nghĩa là quả cầu. Ở đây ta gọi chúng là *lớp*, để khỏi nhầm với vòng của phân tử.

::: figure fig:han-spheres {fig=f4-11-spheres width=0.85}
Các nguyên tử của cysteine quanh tâm. Chữ O nhạt có viền đứt là một bản sao, và bạn sắp biết nó từ đâu mà có.
:::

::: definition def:han-ranking (Xếp hạng các láng giềng) {lean="none: phát biểu về cây nguyên tử thuộc về chương trình máy tính của chương này"}
Hãy so sánh các nhóm của một tâm theo từng lớp, từ trong ra ngoài. Gặp chỗ khác nhau là dừng.

1. *Lớp thứ nhất.* Nguyên tử có số hiệu nguyên tử lớn hơn thì thắng.
2. *Lớp thứ hai.* Chỉ những nhóm còn bằng nhau mới đi tiếp. Với mỗi nhóm, hãy ghi ba nguyên tử gắn vào nguyên tử đầu tiên của nó, không kể tâm, nguyên tử lớn nhất đứng trước. So sánh nguyên tử thứ nhất của hai danh sách, rồi nguyên tử thứ hai, rồi nguyên tử thứ ba. Chỗ khác nhau đầu tiên quyết định.
3. *Các lớp tiếp theo.* Nếu hai danh sách bằng nhau, hãy đi ra thêm một nguyên tử nữa và so sánh theo cùng cách ấy. Bắt đầu với nhánh đứng trên trong danh sách vừa rồi.

Nguyên tử có *liên kết đôi* tính nguyên tử ở đầu bên kia hai lần, có *liên kết ba* thì tính ba lần. Các nguyên tử thêm vào là những bản sao.

Nhóm thắng nhận hạng 1, nhóm cuối cùng nhận hạng 4.
:::

Không kể tâm, carbon còn gắn với ba nguyên tử, còn nitơ chỉ với hai và oxygen chỉ với một. Những chỗ còn dư thì để trống, và chỗ trống thua mọi nguyên tử, kể cả hydrogen.

Chuyện này giống một giải đấu. Phần lớn các nhóm bị loại ngay sau vòng đầu. Chỉ những nhóm hoà nhau mới phải đấu tiếp.

::: example ex:han-rank-alanine (Bốn nhóm của alanine)
*Lớp thứ nhất.* Bốn nguyên tử là N, C, C và H. Nitơ có số lớn nhất, 7, nên $\ce{NH2}$ có hạng 1. Hydrogen có số nhỏ nhất, nên có hạng 4. Hai nguyên tử carbon bằng nhau.

*Lớp thứ hai.* Nguyên tử carbon của $\ce{COOH}$ có một O bằng liên kết đôi và một O bằng liên kết đơn. O thứ nhất tính hai lần, nên danh sách là (O, O, O). Nguyên tử carbon của $\ce{CH3}$ có (H, H, H). O thắng H ngay ở chỗ thứ nhất.

Các hạng là: 1 cho $\ce{NH2}$, 2 cho $\ce{COOH}$, 3 cho $\ce{CH3}$, 4 cho $\ce{H}$. @fig:han-alanine cho thấy hai vòng đấu.
:::

::: figure fig:han-alanine {fig=f4-11-tournament-alanine width=1 interactive=rank-any-four}
Giải đấu của alanine. Một nhóm chỉ đi tiếp sang lớp sau khi nó còn hoà với nhóm khác.
:::

Vì sao có các bản sao? Liên kết đôi phải nặng cân hơn liên kết đơn, nếu không thì $\ce{CHO}$ và $\ce{CH2OH}$ gần như ngang nhau. Bản sao là cách nói điều đó mà chỉ dùng nguyên tử. Nó là một dấu trên giấy, trong phân tử không có nguyên tử nào như thế. @fig:han-copies có ba trường hợp mà bạn cần. Hãy để ý nhóm ở giữa: mỗi đầu của $\ce{C=C}$ nhận một bản sao của đầu kia.

::: figure fig:han-copies {fig=f4-11-double-counts-twice width=1}
Ở trên là nhóm đúng như nó có. Ở dưới là nhóm theo cách tính. Vạch bên trái đi đến tâm.
:::

## Chỗ khác nhau đầu tiên quyết định {#sec:han-first}

Bây giờ hãy thử $\ce{CH2OH}$ với $\ce{C(CH3)3}$, ở bên trái của @fig:han-first-point. Nhóm thứ hai to hơn và nặng hơn. Nếu cộng số hiệu của ba nguyên tử, bạn được $8 + 1 + 1 = 10$ cho nhóm thứ nhất và $6 + 6 + 6 = 18$ cho nhóm thứ hai. Nhưng quy tắc không cộng. Nó so sánh từng chỗ một, và ở chỗ thứ nhất O thắng C. Vậy $\ce{CH2OH}$ thắng.

::: figure fig:han-first-point {fig=f4-11-first-point-of-difference width=1}
Hai lần so sánh ở lớp thứ hai. Hãy đọc mỗi danh sách từ bên trái, và dừng ở chỗ khác nhau đầu tiên.
:::

Từ điển cũng xếp các từ như thế. "Az" đứng sau "abzzzz", vì chữ thứ hai quyết định và chẳng ai nhìn phần còn lại. Nhóm to hay nhỏ, nặng hay nhẹ, có bao nhiêu nguyên tử, đều không có vai trò gì.

::: example ex:han-rank-cysteine (Một lưu huỳnh đấu với ba oxygen)
Chỗ mà alanine có $\ce{CH3}$, cysteine có $\ce{CH2SH}$. @fig:han-cysteine cho thấy giải đấu của nó.

*Lớp thứ nhất.* Vẫn là N, C, C và H. $\ce{NH2}$ có hạng 1, $\ce{H}$ có hạng 4, và hai nguyên tử carbon hoà nhau.

*Lớp thứ hai.* $\ce{CH2SH}$ có (S, H, H). $\ce{COOH}$ có (O, O, O). Ở chỗ thứ nhất, S gặp O, 16 với 8. Lưu huỳnh thắng, và không ai hỏi đến hai nguyên tử hydrogen nữa.

Các hạng là: 1 cho $\ce{NH2}$, 2 cho $\ce{CH2SH}$, 3 cho $\ce{COOH}$, 4 cho $\ce{H}$. Ở alanine, $\ce{COOH}$ đứng thứ hai. Ở cysteine, nó đứng thứ ba.
:::

::: figure fig:han-cysteine {fig=f4-11-tournament-cysteine width=1}
Giải đấu của cysteine. Một nguyên tử lưu huỳnh đưa $\ce{CH2SH}$ lên trước $\ce{COOH}$.
:::

Hãy nhớ điều này cho phần dự đoán của chương. Không nhóm nào dời chỗ. Các chỗ trong không gian vẫn như ở alanine. Chỉ có hạng là thay đổi.

## Khi lớp thứ hai hoà {#sec:han-tie}

Tâm của limonene có ba láng giềng carbon và một hydrogen. @fig:han-tie cho thấy chúng kèm các danh sách.

::: figure fig:han-tie {fig=f4-11-limonene-tie width=1}
Giải đấu của limonene. Hai nhánh của vòng bằng nhau ở hai lớp, và lớp thứ ba quyết định.
:::

Ở lớp thứ hai, nhóm nằm ngoài vòng có (C, C, C), vì nguyên tử carbon đầu tiên của nó có liên kết đôi và tính một carbon hai lần. Nó có hạng 1. Hai nhánh của vòng đều có (C, H, H), nên chúng đi tiếp. Mỗi danh sách có một nguyên tử carbon, và ta đi ra đến đó. Trên đường về phía liên kết đôi, chính carbon này có liên kết đôi, nên danh sách của nó là (C, C, H). Trên đường kia, nó là một $\ce{CH2}$ bình thường với (C, H, H). Ở chỗ thứ hai, C thắng H, và nhánh đi về phía liên kết đôi có hạng 2.

Nếu một nhánh tách ra, ở lớp sau bạn có nhiều danh sách. Hãy so sánh danh sách của các nhánh đứng trên trước. Trong một vòng, bạn có thể đi mãi cho đến khi trở lại một nguyên tử đã đi qua. Hãy ghi nó thêm một lần nữa như một bản sao, rồi dừng ở đó.

Ba lớp có đủ không? Với gần như mọi tâm trong tập này thì đủ. Một số phân tử cần nhiều hơn, và một số cần thêm những quy tắc khác, chẳng hạn khi hai nhóm chỉ khác nhau ở chính cái tay của chúng. Năm 1982, các tác giả của quy tắc công bố một dạng chặt chẽ hơn, sau khi người ta thử dạy nó cho máy tính và thấy có vài điểm chưa đủ rõ [@prelog1982]. Năm 2018, những người viết nhiều chương trình khác nhau đã so sánh kết quả của mình và lập ra một bộ 300 phân tử để kiểm tra các chương trình [@hanson2018]. Các chữ cái trong chương này cũng do một chương trình tìm ra, và một chương trình thứ hai đã kiểm tra lại.

::: check chk:han-ranking
1. Hãy xếp hạng $\ce{OH}$, $\ce{CH3}$, $\ce{H}$ và $\ce{Cl}$.
2. Nhóm nào đứng trên, $\ce{CH2Br}$ hay $\ce{CF3}$?
3. Nhóm nào đứng trên, $\ce{CHO}$ hay $\ce{CH2OH}$? Hãy viết cả hai danh sách.
4. Một người bạn nói rằng $\ce{C(CH3)3}$ đứng trên $\ce{CH2F}$, vì nó có nhiều carbon hơn. Bạn trả lời thế nào?
:::
