---
title: Lời giải
source: content/F7-symmetry-and-group-theory-in-chemistry/13-crystals/solutions.md
source_hash: 62fb84fe
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wlp-lattice
1. A là mạng vuông, B là mạng xiên, C là mạng lục giác, D là mạng có điểm giữa.
2. Bước ngắn nhất đi theo đường chéo, từ một ô trắng đến ô trắng kế tiếp: $5\ \text{cm} \times 1{,}414 = 7{,}07$ cm. Đi sang ô láng giềng thì đen đổi thành trắng, nên đó không phải là một bước.
3. Cặp thứ nhất, với con số $1 \times 1 - 1 \times 0 = 1$. Cặp thứ hai có $\lvert -1 - 1\rvert = 2$ và cứ hai điểm lại bỏ sót một. Cặp thứ ba có $2 - 1 = 1$ và dùng được.
4. Cả hai. Mạng là bộ các bước, còn đặt điểm đầu tiên ở đâu là do bạn chọn.
:::

::: answer chk:wlp-five
1. Phép quay 45° khớp với một hình tám cạnh, nhưng nó sẽ đặt một hình vuông nhỏ vào chỗ của hình tám cạnh ở bên cạnh. Quanh A, phép quay lớn nhất là 90°, và quanh B cũng là 90°.
2. Với một phép quay, tổng là $2\cos\theta$ và không bao giờ vượt quá 2. Vậy ma trận này không phải là phép quay. Nó kéo dài mặt phẳng theo một hướng nào đó.
3. Ở dòng đầu, "bước ngắn nhất của nó dài 1". Ta đã đòi hỏi điều này ở @def:wlp-lattice: không bước nào ngắn hơn một độ dài nhỏ nhất nào đó.
4. Không. Phép quay 72° là một phép của cái vòng. Tinh thể chỉ có những phép đưa mọi phân tử của nó về như cũ.
:::

::: answer chk:wlp-names
1. A là $p2mm$, B là $p2$, và C là $p2gg$. Ở A, viên gạch nào cũng đứng ngay trên viên dưới. Ở B, mỗi hàng lệch một phần ba viên, nên chỉ còn phép quay nửa vòng. Ở C, kiểu xếp gọi là xương cá, viên gạch nào cũng gặp viên kế tiếp dưới góc vuông.
2. $p31m$.
3. Làm phép trượt gương hai lần thì được một phép đẩy đơn thuần. Bông tuyết có chỗ kết thúc, nên không phép đẩy nào đưa nó về trùng với chính nó. Tinh thể thì kéo dài mãi, ít nhất là trong ý nghĩ của ta.
4. $p1$, $p2$, $p3$, $p4$ và $p6$.
:::

::: answer chk:wlp-names-in-space
1. $P2_1/c$: điểm ở các đỉnh, lớp $2/m$ hay $\mathrm{C_{2h}}$, và cả $2_1$ lẫn $c$ đều có kèm phép đẩy. $Fm\bar3m$: điểm ở các đỉnh và các mặt, lớp $m\bar3m$ hay $\mathrm{O_h}$, và không kí hiệu nào trong ba kí hiệu có kèm phép đẩy. $P2_12_12_1$: điểm ở các đỉnh, lớp 222 hay $\mathrm{D_2}$, và cả ba trục đều là trục xoắn.
2. Cao hơn một ô, và không bị quay. Với $4_2$ thì bạn cao hơn hai ô.
3. Không. Nó có tâm.
4. Mạng không cho phép phép quay bậc 5. Một phân tử có nhóm này vẫn ngồi được trong tinh thể, nhưng khi ấy trục của nó không phải là trục của tinh thể.
5. Mười: các phép quay bậc 1, 2, 3, 4 và 6 không có gương, và cũng năm bậc ấy có gương.
:::

::: answer chk:wlp-quasi
1. LSLLSLSL, rồi LSLLSLSLLSLLS. Chúng có 8 và 13 đoạn, và 5 + 8 là 13.
2. Đếm thôi thì chưa đủ. Tỉ số 500/309 là 1,618, nhưng người ta có thể xếp chính những đoạn ấy theo thứ tự nào cũng được. Hãy tìm hai chữ S cạnh nhau hoặc ba chữ L liền nhau, dùng quy tắc theo chiều ngược lại, rồi tìm lần nữa.
3. Không. Điểm sắc nét cho thấy trật tự vươn đi xa. Vòng sáu thì hợp với một mạng, nhưng tự chúng không chỉ ra rằng có mạng.
4. Câu thứ hai.
:::

## Những bước đầu tiên

::: answer exr:wlp-find-steps
(a) Hai mũi tên 5,0 cm vuông góc với nhau. (b) 3,5 cm, và không. (c) 7,1 cm. (d) $p4mm$.
:::

::: solution exr:wlp-find-steps
(a) Các chấm làm thành một lưới ô vuông, với một vòng tròn ở giữa mỗi ô. Các bước ngắn nhất đi từ một chấm đến chấm kế tiếp, dọc theo cạnh của ô vuông.

(b) Đó là nửa đường chéo: $\tfrac12 \times 5{,}0 \times 1{,}414 = 3{,}54$ cm. Mũi tên đi từ đỉnh đến chỗ lõm, nên nó đặt một đỉnh vào nơi có chỗ lõm. Nó không phải là một bước.

(c) Đường ấy chạy dọc theo đường chéo của các ô vuông. Bạn thấy một làn sóng: đỉnh, chỗ lõm, đỉnh. Từ đỉnh đến đỉnh là 7,07 cm. Đó là một bước của mạng, $\mathbf a + \mathbf b$, nhưng không phải là bước ngắn nhất.

(d) Phép quay một phần tư vòng quanh một đỉnh thì khớp, và qua mỗi đỉnh có những đường gương. Phép quay một phần tư vòng quanh một chỗ lõm cũng khớp, và cũng có đường gương đi qua đó. Vậy tâm bậc 4 nào cũng nằm trên một đường gương.
:::

::: answer exr:wlp-seven
(a) 1,247, không phải số nguyên. (b) 51,4°, 102,9° và 154,3°; cặp cuối có tổng 0,445. (c) 0,868; với mọi bậc trên 6.
:::

::: solution exr:wlp-seven
(a) $2\cos(51{,}43°) = 1{,}247$. Với một phép quay mà mạng cho phép thì đây phải là số nguyên (@eq:wlp-whole). Vậy người thợ sơn nói sai.

(b) Các góc là một, hai và ba lần 51,43°. Tổng của hai mũi tên dài 1 có độ dài $2\cos(\varphi/2)$. Ta được 1,802; 1,247 và 0,445. Số cuối cùng ngắn hơn bước ngắn nhất.

(c) Hiệu có độ dài $2\sin(\varphi/2)$ với $\varphi = 51{,}43°$, tức là 0,868. Nó ngắn hơn 1 khi $\varphi$ nhỏ hơn 60°. Vậy hình vẽ đơn giản này loại hết các bậc từ 7 trở đi. Chỉ với bậc 5 thì ta cần đến tổng thay cho hiệu.
:::

::: answer exr:wlp-octagons
(a) Bậc 4, $p4mm$. (b) 24,1 cm. (c) 17 %. (d) Hình tám cạnh có phép quay ấy, còn sàn thì không.
:::

::: solution exr:wlp-octagons
(a) Quanh điểm giữa của một hình tám cạnh và quanh điểm giữa của một hình vuông đều có phép quay một phần tư vòng. Có đường gương đi qua cả hai loại điểm.

(b) Hai hình tám cạnh có chung một cạnh, nên khoảng cách giữa hai điểm giữa bằng bề ngang của một hình tám cạnh. Với cạnh dài 1, bề ngang ấy là $1 + \sqrt2 = 2{,}414$, vì mỗi cạnh xiên chiếm $\tfrac12\sqrt2$ của bề ngang. Với 10 cm, ta được 24,1 cm.

(c) Trong mỗi ô vuông của mạng, 24,1 cm nhân 24,1 cm, có một hình vuông nhỏ 10 cm nhân 10 cm. Phần ấy là $1/2{,}414^2 = 0{,}172$.

(d) Đúng: hình tám cạnh nào cũng khớp sau khi quay 45°. Sai: một viên gạch không phải là hình mẫu. Quay 45° quanh điểm giữa của nó thì các hình vuông nhỏ sẽ nằm vào nơi trước đó là hình tám cạnh.
:::

## Cần nghĩ thêm

::: answer exr:wlp-six-patterns
(a) A 4, B 4, C 6, D 4, E 1, F 2. (b) A $p4mm$, B $p4gm$, C $p6mm$, D $p4$, E $cm$, F $p2mg$. (d) Chỉ ở E.
:::

::: solution exr:wlp-six-patterns
(a) và (b) *A*, những núm tròn trên một lưới ô vuông, có phép quay một phần tư vòng và có đường gương qua mọi tâm. *B* có những thanh lần lượt nằm ngang và đứng dọc. Phép quay một phần tư vòng khớp quanh điểm nơi bốn thanh gặp nhau, và không đường gương nào đi qua điểm này. Vậy cái khoá dẫn đến $p4gm$. *C*, những núm tròn trên một lưới lục giác, có bậc 6 và có gương. *D* có những cái chong chóng nhỏ. Chúng quay được 90°, nhưng gương nào cũng sẽ lật các cánh quạt sang phía kia. *E*, những góc nhọn đều chỉ lên trên, có gương chạy từ trên xuống dưới và không có phép quay nào. Các góc của một hàng đứng trên khoảng trống của hàng dưới, nên giữa các đường gương có đường trượt. *F* có những hàng thanh nghiêng, lần lượt nghiêng sang phải và sang trái. Phép quay nửa vòng khớp quanh điểm giữa của mỗi thanh. Đường gương nằm ngang ở giữa các hàng, còn đường trượt chạy thẳng đứng. Các tâm trong những thanh ấy không nằm trên đường gương nào.

(c) Nhìn từ trên xuống, bạn thấy hai thanh nằm ngang và hai thanh đứng dọc. Nhìn từ phía trước, các thanh nằm ngang trông như những cái hộp dài và thấp, cao 3 mm, còn các thanh đứng dọc trông như những cái hộp hẹp, vì bạn thấy đầu của chúng.

(d) Mọi tấm khác đều có phép quay nửa vòng, nên đặt ngược đầu thì trông vẫn như cũ. Ở E, khi ấy các góc nhọn chỉ xuống dưới.
:::

::: answer exr:wlp-two-colours
(a) $c2mm$. (b) $p2mm$. Mọi phép đưa một hàng đỏ đến một hàng trắng đều mất. (c) Nó cao hai hàng và không còn xiên nữa. (d) Không.
:::

::: solution exr:wlp-two-colours
(a) Đây là bức tường trong ví dụ.

(b) Các đường gương thẳng đứng qua điểm giữa của các viên gạch vẫn còn, và các đường nằm ngang qua giữa các hàng cũng vậy. Phép quay nửa vòng quanh điểm nằm giữa hai láng giềng chéo nhau thì đổi đỏ thành trắng, nên nó mất. Bây giờ tâm nào cũng nằm trên một đường gương, và các đường gương chạy theo hai hướng: $p2mm$.

(c) Không tính màu thì bức tường trở lại khi lên một hàng và sang bên nửa viên. Tính màu thì bạn phải lên hai hàng, và khi ấy bạn ở ngay phía trên chỗ bắt đầu.

(d) Trong chính hàng ấy thì gương khớp, vì hai bên viên gạch đỏ đều là gạch trắng. Ở hàng dưới, đường ấy đi qua một mạch vữa có đỏ ở một bên và trắng ở bên kia. Gương đổi chỗ chúng. Vậy nó không khớp.
:::

::: answer exr:wlp-matrix-six
(a) $\mathbf a \to \mathbf b$ và $\mathbf b \to \mathbf b - \mathbf a$. Hai cột là $(0, 1)$ và $(-1, 1)$. (b) 1, đúng bằng $2\cos 60°$. (c) Phép quay nửa vòng. (d) Phép quay một phần tư vòng, trong một mạng vuông.
:::

::: solution exr:wlp-matrix-six
(a) Mũi tên $\mathbf b$ nằm ở 60°, nên nó là $\mathbf a$ đã quay. Còn $\mathbf b$ đã quay thì nằm ở 120°. Đó là $\mathbf b - \mathbf a$: đi dọc theo $\mathbf b$ rồi lùi một bước dọc theo $\mathbf a$.
$$ M = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}. $$

(b) $0 + 1 = 1$, và $2\cos 60° = 1$. Ma trận này không phải là ma trận ở @ex:wlp-whole-numbers-only, nhưng tổng thì vẫn vậy.

(c) $M^2$ có hai cột $(-1, 1)$ và $(-1, 0)$, còn $M^3$ có hai cột $(-1, 0)$ và $(0, -1)$. Bước nào cũng bị lật ngược: đó là phép quay nửa vòng. Ba lần 60° là 180°, nên bạn có thể biết trước.

(d) Nó đưa $\mathbf a$ đến $\mathbf b$ và đưa $\mathbf b$ đến $-\mathbf a$. Tổng là 0, nên $\theta$ là 90°. Hai bước dài bằng nhau và vuông góc với nhau.
:::

::: answer exr:wlp-bricks-thousand
(a) Khoảng 3 mm. (b) Khoảng 17 bước, tức là 4 m. (c) Sai số được chia cho mọi bước nằm giữa hai đầu.
:::

::: solution exr:wlp-bricks-thousand
(a) Một mạch vữa rộng khoảng 1 cm, và mép của nó sần sùi. Ước đoán 3 mm cho vị trí của một mạch là hợp lí.

(b) Bạn đọc hai mạch. Gộp lại, sai số của chúng vào khoảng $3\ \text{mm} \times 1{,}4 = 4$ mm. Một phần nghìn của 25 cm là 0,25 mm. Vậy $N$ phải vào khoảng $4/0{,}25$, tức là 16 đến 17, và mảnh tường dài khoảng 4 m. Cách này chỉ đúng nếu người thợ không dùng gạch mỗi lúc một dài hơn trên đường đi.

(c) Một hạt cỡ nửa milimét có khoảng một triệu ô trong một hàng. Tất cả cùng góp phần vào phép đo, nên ta biết bước rất chính xác, và các điểm sáng cũng sắc nét. Với mười ô, mỗi sai số nặng hơn nhiều, và các điểm trở nên rộng.
:::

::: answer exr:wlp-count-long-short
(a) 34 đoạn (21 L, 13 S), 55 đoạn (34 L, 21 S), 89 đoạn (55 L, 34 S). (b) Từ dòng 9 trở đi. (c) 123 cm. (d) Không.
:::

::: solution exr:wlp-count-long-short
(a) Mỗi số là tổng của hai số trước nó: 13 + 21 = 34, và cứ thế. Số chữ L trong một dòng bằng số đoạn của cả dòng trước.

(b) Một phần nghìn của 1,618 là 0,0016. Dòng 8 có 21/13 = 1,6154, lệch 0,0026. Dòng 9 có 34/21 = 1,6190, lệch 0,0010. Các dòng sau còn gần hơn.

(c) $55 \times 1{,}618 + 34 \times 1 = 123{,}0$ cm.

(d) Không có hai chữ S cạnh nhau, và không có ba chữ L. Vậy thoạt nhìn thì mọi thứ đều ổn. Bây giờ hãy dùng quy tắc theo chiều ngược lại. Các mảnh là LS, L, LS, LS, LS, L, LS, và chúng trở thành LSLLLSL. Ở đây có ba chữ L liền nhau. Ba chữ L không thể xuất hiện, vì quy tắc chỉ làm ra một chữ L từ một chữ L (có S theo sau) hoặc từ một chữ S, mà hai chữ S không bao giờ đứng cạnh nhau. Vậy hàng ấy sai.
:::

::: answer exr:wlp-one-direction
(a) Dọc theo trục; trong mặt gương; nó lật ngược mọi mũi tên. (b) Mũi tên sẽ phải nằm dọc theo cả hai trục. (c) $\mathrm{C}_1$, $\mathrm{C}_2$, $\mathrm{C}_3$, $\mathrm{C}_4$, $\mathrm{C}_6$, $\mathrm{C_s}$, $\mathrm{C_{2v}}$, $\mathrm{C_{3v}}$, $\mathrm{C_{4v}}$, $\mathrm{C_{6v}}$: mười. (d) Không. $\mathrm{D_3}$ cho điện áp mà không cho phép có mũi tên.
:::

::: solution exr:wlp-one-direction
(a) Phép quay làm mọi mũi tên không nằm dọc theo trục của nó phải dời đi. Gương lật ngược phần của mũi tên đứng vuông góc với mặt gương. Phép nghịch đảo lật ngược cả mũi tên.

(b) Một mũi tên không thể nằm dọc theo hai đường thẳng khác nhau. Vậy mọi họ có phép quay nửa vòng quanh trục ngang đều bị loại, và các nhóm của hình lập phương và hình tứ diện cũng vậy.

(c) Trong phần còn lại, ta gạch bỏ những lớp có gương ngang trục, những lớp có tâm, và $\mathrm{S_4}$, vì nó đưa mũi tên sang phía kia. Còn lại $\mathrm{C}_n$ và $\mathrm{C}_{n\mathrm{v}}$, và $\mathrm{C_s}$ với một mũi tên nằm trong gương của nó. Ở $\mathrm{C_1}$ thì mũi tên nào cũng được phép.

(d) Trong bảng, 20 lớp có thể cho điện áp và 10 lớp cho phép có mũi tên. Thạch anh có lớp $\mathrm{D_3}$. Lúc nghỉ, nó không có đầu cộng, nhưng khi bị ép dọc theo một trong các trục nửa vòng thì hướng này trở nên đặc biệt, và khi ấy mũi tên có thể xuất hiện.
:::

::: answer exr:wlp-palace
(a) pg và pgg. (b) Chẳng hạn về màu, và về việc cái gì được tính là một hình mẫu. (c) Xem lời giải. (d) Quy tắc của riêng bạn.
:::

::: solution exr:wlp-palace
(a) Danh sách của Grünbaum thiếu p2, pg, pgg và p3m1. Danh sách của Bodner thiếu p2, pmg và p3m1. Vậy pg và pgg là hai nhóm chỉ Bodner có. Ngược lại, pmg có trong danh sách của Grünbaum mà không có trong danh sách của Bodner.

(b) Có tính màu hay không; cần bao nhiêu bước theo mỗi hướng thì mới gọi là hình mẫu; một đường viền có được tính không; những hoạ tiết được hình dung là đan trên dưới vào nhau có được coi là phẳng không; chỗ lệch do tay người được lớn đến đâu; một mảnh nằm trong bảo tàng có thuộc về cung điện không.

(c) Đi xem lâu hơn thì chỉ có thể thêm tên. Vậy pg và pgg có thể đến từ việc xem nhiều tường hơn. Nhưng pmg có trong danh sách năm 1986 mà không có trong danh sách năm 2013. Điều này không thể đến từ việc xem nhiều tường hơn. Hẳn hai bên đã nhìn những chỗ khác nhau, hoặc đã đặt cho cùng một chỗ hai cái tên khác nhau.

(d) Một quy tắc tốt nêu rõ màu, kích thước, địa điểm và độ lệch cho phép. Phép thử là một người thứ ba ra đúng con số ấy.
:::

::: answer exr:wlp-ice-corners
(a) 3,673 Å. Hai lần: quay 120° và đi một ô. Ba lần: quay 180° và đi một ô rưỡi. (b) 0°, 120° và 240°. (c) Khoảng 136 000 ô; một phần 270 000. (d) Vì không ai nhìn thấy được một phép đẩy 3,7 Å.
:::

::: solution exr:wlp-ice-corners
(a) $7{,}346/2 = 3{,}673$ Å. Hai lần: 120° và $c$. Cả đoạn $c$ là một bước, nên phép quay 120° là một phép không cần đẩy. Ba lần: 180° và $\tfrac32c$, mà sau một bước lùi thì cũng là 180° và $\tfrac12c$.

(b) Các phép quay 60°, 180° và 300° cần nửa $c$.

(c) $1{,}0 \times 10^{-4}\ \text{m} / 7{,}346 \times 10^{-10}\ \text{m} = 136\,000$. Phép đẩy là nửa ô, nên nó vào khoảng một phần 270 000 của bề dày.

(d) Ở mặt ngoài của bông tuyết, chỉ các hướng là đáng kể, và một phép đẩy 3,7 Å không làm thay đổi hướng nào. Các nhánh mọc theo sáu hướng, và trong lớp tinh thể thì sáu hướng ấy như nhau. Lớp có phép quay 60°, và các nhánh không đòi gì hơn. Còn việc cả sáu nhánh của một bông tuyết thường có *những nhánh con* giống nhau là chuyện khác. Muốn thế, thời tiết phải như nhau cho cả sáu nhánh trong lúc chúng mọc.
:::

::: answer exr:wlp-say-what-not
(a) và (b) Xem lời giải. (c) Trong nhóm không gian không có độ dài nào và không có khối lượng nào.
:::

::: solution exr:wlp-say-what-not
(a) Hình dạng của hộp, với đáy 120°. Lớp tinh thể, và cùng với nó là điều này: bị ép thì không sinh ra điện áp. Mọi hướng mà phép quay 60° đưa vào nhau đều như nhau, chẳng hạn khi nhiệt chảy theo hướng ngang trục chính.

(b) Loại hạt và loại liên kết, các độ dài $a$ và $c$, số nguyên tử trong hộp, khối lượng riêng, nhiệt độ nóng chảy, màu. Không điều nào trong số đó nằm trong cái tên.

(c) Nước đá có nổi hay không là tuỳ khối lượng riêng của nó: khối lượng trong hộp chia cho thể tích của hộp. Nhóm không cho bạn biết cả hai thứ ấy. Magnesium có chính nhóm này mà lại chìm. Đối xứng nói cái gì phải bằng nhau và cái gì phải bằng 0. Nó không bao giờ nói một thứ lớn bao nhiêu.
:::

## Khó hơn

::: hint exr:wlp-two-glides
Đưa kết quả của phép trượt gương thứ nhất vào phép thứ hai. Một phép đưa $(x, y)$ đến $(p - x, q - y)$ là phép quay nửa vòng. Nó để yên điểm nào?
:::

::: answer exr:wlp-two-glides
(a) $(-x - \tfrac12, -y + \tfrac12)$, một phép quay nửa vòng. (b) Ở $(-\tfrac14, \tfrac14)$, không nằm trên đường nào. (c) Tâm ở $(\tfrac14, -\tfrac14)$. (d) $p2gg$. (e) Ở $(-\tfrac14, 0)$, và $p2mg$.
:::

::: solution exr:wlp-two-glides
(a) Phép trượt gương thứ nhất cho $(x + \tfrac12, -y)$. Phép thứ hai đổi dấu con số thứ nhất và cộng $\tfrac12$ vào con số thứ hai: $(-x - \tfrac12, -y + \tfrac12)$.

(b) Phép quay nửa vòng giữ yên điểm có $x = -x - \tfrac12$ và $y = -y + \tfrac12$. Đó là $(-\tfrac14, \tfrac14)$. Hai đường trượt là $y = 0$ và $x = 0$. Điểm ấy cách cả hai một phần tư bước.

(c) Thứ tự kia cho $(-x + \tfrac12, -y - \tfrac12)$ với tâm $(\tfrac14, -\tfrac14)$. Hai kết quả hơn kém nhau bước $(1, -1)$. Vậy thứ tự là quan trọng, nhưng đằng nào thì cả hai phép quay nửa vòng cũng nằm trong nhóm.

(d) Phép quay lớn nhất bậc 2, không có gương, có phép trượt gương: $p2gg$. Không ai đòi có các phép quay nửa vòng. Chúng tự đến.

(e) Phép trượt gương trước, rồi phép gương: $(-x - \tfrac12, -y)$. Tâm là $(-\tfrac14, 0)$. Nó nằm trên đường trượt, và không nằm trên đường gương $x = 0$. Chỉ có gương theo một hướng: $p2mg$.
:::

::: hint exr:wlp-lattice-half-turn
Có bước $\mathbf s$ nào thì cũng có bước lùi của nó, $-\mathbf s$. Với (b), hãy bắt đầu bằng phép quay nửa vòng quanh một điểm, rồi đi một bước. Với (c), hãy thay "phép quay nửa vòng" bằng "phép nghịch đảo".
:::

::: answer exr:wlp-lattice-half-turn
(a) Phép quay nửa vòng quanh một điểm đưa $\mathbf s$ đến $-\mathbf s$. (b) Bốn loại. (c) Trong không gian, phép nghịch đảo cũng làm đúng như vậy. Chỉ 11 lớp có tâm mới có thể là lớp của một mạng. (d) Không.
:::

::: solution exr:wlp-lattice-half-turn
(a) Đặt gốc toạ độ vào điểm ấy. Mỗi điểm khác là $m\,\mathbf a + n\,\mathbf b$. Phép quay nửa vòng đưa nó đến $-m\,\mathbf a - n\,\mathbf b$, và đây cũng là một điểm của mạng.

(b) Hãy làm phép quay nửa vòng quanh gốc, rồi đi bước $\mathbf s$. Điểm ở $\mathbf r$ đi đến $\mathbf s - \mathbf r$. Điểm $\tfrac12\mathbf s$ ở nguyên chỗ, nên đây là phép quay nửa vòng quanh điểm nằm chính giữa gốc và $\mathbf s$. Các điểm giữa ấy là $\tfrac12(m\,\mathbf a + n\,\mathbf b)$. Nếu không kể các bước thì chỉ còn câu hỏi $m$ và $n$ là chẵn hay lẻ. Như thế có $2 \times 2 = 4$ loại: chính các điểm của mạng, điểm giữa của hai loại cạnh, và điểm giữa của ô.

(c) Trong không gian, phép nghịch đảo đưa $\mathbf s$ đến $-\mathbf s$. Vậy mạng nào cũng có tâm, và chỉ lớp có tâm mới có thể thuộc về một mạng. Còn lại 11 lớp. Thật ra chỉ 7 lớp trong số đó xuất hiện, mỗi hệ một lớp, vì các điểm của một mạng có nhiều gương hơn mức ta đòi hỏi.

(d) Không. Lớp của một tinh thể là lớp của thứ *ngồi* trên mạng. Hoạ tiết có thể không có đối xứng nào, và khi ấy chỉ còn lại các bước. Các điểm ở bên dưới nó thì vẫn có những tâm của chúng.
:::

::: hint exr:wlp-friezes
Đường chạy giữa diềm phải trùng lại với chính nó. Vậy mỗi phép, khi bỏ phần đẩy đi, là một trong bốn phép: $E$, phép quay nửa vòng, gương nằm ngang, gương thẳng đứng. Những bộ nào trong các phép này khép kín? Gương thẳng đứng có thể kèm một phép đẩy mà bạn không gạt đi được không?
:::

::: answer exr:wlp-friezes
(a) Phép quay nửa vòng; một gương nằm ngang và các gương thẳng đứng; một phép trượt gương dọc theo đường giữa. (b) $1 + 1 + 1 + 2 + 2 = 7$. (c) Xem bảng. (d) Một phép quay quanh trục của cái vòng.
:::

::: solution exr:wlp-friezes
(a) Đường giữa phải trùng lại với chính nó. Phép quay 180° quanh một điểm của đường này làm được, và không phép quay nào khác làm được. Gương thì phải là chính đường ấy hoặc đứng vuông góc với nó. Phép trượt gương chỉ có thể chạy dọc theo đường ấy, với nửa bước.

(b) Hãy bỏ các phép đẩy đi. Các nhóm lấy từ bốn phép ấy là: chỉ $E$; $E$ với phép quay nửa vòng; $E$ với gương thẳng đứng; $E$ với gương nằm ngang; cả bốn. Gương thẳng đứng kèm phép đẩy dọc theo đường giữa là một gương thẳng đứng ở chỗ khác. Phép quay nửa vòng kèm phép đẩy là một phép quay nửa vòng ở chỗ khác. Vậy với hai phép này, phép đẩy không cho gì mới. Với gương nằm ngang thì có: nó đứng ở đó như một gương hoặc như một phép trượt gương. Vì thế nhóm thứ tư cho hai loại và nhóm thứ năm cho hai loại. Cộng lại là $1 + 1 + 1 + 2 + 2 = 7$.

(c)

| Những phép ngoài bước | Chữ |
| ---------------------------------------- | ---------------- |
| không có | FFFF |
| phép quay nửa vòng | NNNN |
| gương thẳng đứng | AAAA |
| gương nằm ngang | DDDD |
| phép trượt gương | LΓLΓ |
| phép quay nửa vòng, gương thẳng đứng, phép trượt gương | VΛVΛ |
| phép quay nửa vòng, gương thẳng đứng, gương nằm ngang | HHHH |

(d) Nhìn từ trên xuống, vương miện là một vòng tròn có một dấu cho mỗi chữ. Nhìn từ bên cạnh, bạn thấy các chữ, hẹp lại ở đầu bên trái và đầu bên phải. Bước đã trở thành một phép quay đi một phần của vòng tròn. Vậy một cái vòng có $n$ bước thì có một nhóm điểm với trục bậc $n$. Bảy loại diềm chuyển thành bảy họ của Chương 2: $\mathrm{C}_n$, $\mathrm{D}_n$, $\mathrm{C}_{n\mathrm{v}}$, $\mathrm{C}_{n\mathrm{h}}$, $\mathrm{S}_{2n}$, $\mathrm{D}_{n\mathrm{d}}$ và $\mathrm{D}_{n\mathrm{h}}$.
:::
