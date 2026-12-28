---
title: Lời giải
source: content/P6-statistical-thermodynamics/09-leftover-entropy/solutions.md
source_hash: 8d673467
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lef-close-the-gap
1. Việc nóng chảy phải mang vào $21{,}99 + 3{,}27 = 25{,}26$ J/(K mol). Nhân với 273,15 K thì được 6900 J/mol, chứ không phải 6007. Ở đây không phòng thí nghiệm nào lệch 15 %.
2. $8/273{,}15 = 0{,}03$ J/(K mol). Đó là một phần trăm của khoảng hụt.
3. Không. Dây đốt mang nhiệt vào và cho biết bao nhiêu entropy đã vào *cùng với* nhiệt. Cái gì đã có sẵn từ trước thì nó không cho thấy. Cuốn sổ sẽ ra thấp hơn thật 3,3, và đó đúng là điều ta thấy.
:::

::: answer chk:lef-find-the-fault
Đường nối giữa phân tử thứ nhất và phân tử thứ hai của hàng trên có hai nguyên tử hydrogen. Ở đó quy tắc thứ nhất bị phạm. Phân tử ở giữa hàng dưới có ba nguyên tử hydrogen ở gần, và ở đó quy tắc thứ hai bị phạm. Mọi đường nối khác có một nguyên tử, và mọi phân tử khác có hai.
:::

::: answer chk:lef-three-lines
1. $2^3 = 8$ cách đặt: 1, 3, 3 và 1 cách trong số đó có 0, 1, 2 và 3 dấu ở gần. Vậy 6 cách hợp lệ.
2. Mỗi điểm có ba đường nối và dùng chung mỗi đường với một láng giềng: 1,5.
3. $2^{1{,}5}\times\tfrac68 = 2{,}12$. (Với tám điểm của một mạng như thế, có mép nối liền, chương trình của chúng tôi tìm được 450 cách đặt hợp lệ. Tức là 2,15 cho mỗi điểm.)
:::

::: answer chk:lef-larger-sheet
1. B, ở 1,574. Các bước đi xuống là 0,317; 0,094; 0,040 và 0,021, và bước nào cũng nhỏ hơn bước trước. Một bước chừng 0,013 thì hợp. A nằm cao hơn tấm 36 phân tử, nên dãy số sẽ phải quay ngược lại. C nằm dưới vạch của Lieb.
2. Nếu các con số tiếp tục như lúc đầu, chúng tiến đến con số của Lieb từ phía trên và không bao giờ xuống dưới nó. Năm con số không chứng minh được điều này. Chúng chỉ làm cho nó dễ tin.
:::

## Những bước đầu tiên

::: solution exr:lef-row-of-three
*(a)* 6.

*(b)* Nếu nguyên tử hydrogen của đường nối chung ở gần B, B cần thêm một nguyên tử trên ba đường còn tự do: 3 cách. Nếu nó ở xa, B cần hai nguyên tử trên ba đường: lại 3 cách.

*(c)* $6\times3\times3 = 54$.

*(d)* $6\times3^{N-1} = 2\times3^N$. Không. Cả hai trường hợp đều cho số 3. Một hàng không có vòng nào, và phép đếm là chính xác.
:::

::: solution exr:lef-three-ends
*(a)* $R\ln3 = 9{,}13$ J/(K mol).

*(b)* $\mathrm{e}^{9{,}0/8{,}3145} = 2{,}95$. Gần bằng ba, vậy tinh thể gần như được tự do chọn.

*(c)* Các phân tử đã tìm được trật tự, hoặc gần như thế. Có lẽ 0,3 chỉ là độ không chắc chắn của phép đo.
:::

::: solution exr:lef-name-the-setting
*(a)* NNFF, NFNF, NFFN, FNNF, FNFN, FFNN: sáu cách.

*(b)* NFNF có các nguyên tử hydrogen ở trên và ở dưới, còn NNFF có chúng ở trên và ở bên phải. Vẽ thành mũi tên: với NFNF, các mũi tên trên đường nối lên và xuống thì đi ra, các mũi tên bên trái và bên phải thì đi vào. Với NNFF, các mũi tên lên và phải đi ra, hai mũi tên kia đi vào.

*(c)* Của hình vẽ. Phép đếm chỉ hỏi những đường nối *nào* bị chiếm. Trong nước đá thật, bốn đường nối đi đến bốn đỉnh của một tứ diện, và cặp nào cũng làm thành cùng một góc. Ở đó, cả sáu cách thật sự như nhau.
:::

::: solution exr:lef-which-remembers
*(a)* Bằng không. Một quả cầu nhìn từ hướng nào cũng thế, nên chỉ có một cách.

*(b)* Nhiều nhất $R\ln2 = 5{,}76$ J/(K mol). Câu hỏi là nằm sai cách có tốn nhiều không, và ở đây thì tốn ít.

*(c)* Bằng không. Từng có hai cách, nhưng nằm sai cách thì tốn nhiều, và tinh thể tìm được trật tự ở 98 K, khi các phân tử vẫn còn quay được.

*(d)* Bằng không. Quay nửa vòng thì phân tử lại y như trước. Hai cách mà không ai phân biệt được thì là một.

*(e)* Có một phần, và ta không đếm được. Thuỷ tinh không có mạng, nên chỉ hỏi một phân tử nằm ở chỗ của nó ra sao thì chưa đủ.
:::

## Hai ý cùng một lúc

::: solution exr:lef-four-ways
*(a)* Cánh đặc biệt có bốn hướng: 4 cách, và $R\ln4 = 11{,}53$ J/(K mol).

*(b)* $\mathrm{e}^{10{,}1/8{,}3145} = 3{,}37$.

*(c)* Các tỉ lệ là 0,5 và ba lần 0,1667. Vậy $-R\left[0{,}5\ln0{,}5 + 3\times0{,}1667\ln0{,}1667\right] = 8{,}3145\times(0{,}3466 + 0{,}8959) = 10{,}33$ J/(K mol).

*(d)* Một con số không định được cả một danh sách tỉ lệ. Hai hướng tốt, mỗi hướng 0,38, và hai hướng xấu, mỗi hướng 0,12, cũng cho 10,3. Tia X hoặc neutron có thể quyết định.
:::

::: solution exr:lef-other-heat
*(a)* Dòng hoá hơi là $44\,900/298{,}15 = 150{,}60$, và tổng là 188,43 J/(K mol). Khoảng hụt chỉ còn 0,28.

*(b)* @eq:ice-cc với hai áp suất: $\ln(4247/2339) = 0{,}5964$, và $1/293{,}15 - 1/303{,}15 = 1{,}1253\times10^{-4}$ trên kelvin. Vậy $\Delta_\mathrm{vap}H = 8{,}3145\times0{,}5964/(1{,}1253\times10^{-4}) = 44{,}07$ kJ/mol.

*(c)* Áp kế đứng về phía 44,01, còn 44,9 thì quá cao 1,9 %. Con số trong cuốn vở sai, và khoảng hụt trở lại.
:::

::: solution exr:lef-other-nets
*(a)* Mỗi đường nối thuộc về hai điểm, nên mỗi điểm ứng với $z/2$ đường nối và $2^{z/2}$ cách đặt. Ở một điểm, $z$ đường nối có $2^z$ cách đặt, và các cách hợp lệ là các cách chọn nửa nào của số đường nối đi ra. Số cách đặt nhân với tỉ lệ hợp lệ thì được công thức.

*(b)* $z=2$: $2\times\tfrac24 = 1$. $z=4$: $4\times\tfrac6{16} = 1{,}5$. $z=6$: $8\times\tfrac{20}{64} = 2{,}5$.

*(c)* Mỗi điểm có một mũi tên vào và một mũi tên ra, nghĩa là mọi mũi tên chạy theo cùng một chiều. Như thế có 2 cách đặt hợp lệ, với vòng dài bao nhiêu cũng vậy. Tính cho mỗi điểm, đó là $2^{1/N}$, và với một vòng dài thì nó tiến đến 1. Kết quả khớp.

*(d)* $152^{1/4} = 3{,}51$, còn phép đếm ngắn cho 2,5. Khi mép nối liền, bốn điểm của mạng này nằm sát nhau đến mức cặp nào cũng nối với nhau bằng hai đường. Vậy có cả một đám vòng ngắn, và ở đó phép đếm ngắn kém nhất. Một mạng lớn sẽ đến gần hơn nhiều.
:::

::: solution exr:lef-mixed-salt
*(a)* $-R\left[0{,}3\ln0{,}3 + 0{,}7\ln0{,}7\right] = 5{,}08$ J/(K mol).

*(b)* 1,12 J/(K mol). Tức là hơn một phần năm của (a). Vài vị khách lạ đầu tiên có gần như cả tinh thể để chọn chỗ, nên mỗi vị khách mang vào nhiều entropy.

*(c)* Bằng không, hoặc gần như thế: một hoạ tiết là một cách. Thành phần thì vẫn vậy. Entropy dư thuộc về *lịch sử* của một tinh thể, chứ không thuộc về công thức của nó.
:::

::: solution exr:lef-heavy-ice
*(a)* Vẫn thế, 3,37 J/(K mol) theo phép đếm ngắn. Không có gì thay đổi: phép đếm chỉ biết đường nối và điểm, không biết khối lượng.

*(b)* Mỗi phân tử có hai chỗ hydrogen, và mỗi chỗ có H hoặc D: $2R\ln2 = 11{,}53$ J/(K mol).

*(c)* Có, trong trường hợp thứ nhất. Nhiệt không cho thấy sự trộn lẫn đã có sẵn trong nước đá, và ba chất khí để riêng cũng không có nó. Nhưng một phần nằm giấu trong các phân tử: HDO có hai cách mà $\ce{H2O}$ không có, vì hai nguyên tử hydrogen của nó khác nhau. Với mỗi mol HDO, như thế là thêm $R\ln2$. Một nửa số phân tử là HDO, nên phần này là $\tfrac12R\ln2 = 2{,}88$, và khoảng hụt là $3{,}37 + 2{,}88 = 6{,}25$ J/(K mol). Trong trường hợp thứ hai còn cộng thêm sự trộn lẫn của ba chất khí. Tỉ lệ của chúng là một phần tư, một nửa và một phần tư, và như thế cho $1{,}5R\ln2 = 8{,}64$. Bây giờ toàn bộ 11,53 có trong cuốn sổ thứ hai, và khoảng hụt là $3{,}37 + 11{,}53 = 14{,}9$ J/(K mol).
:::

::: solution exr:lef-turn-a-ring
*(a)* Ở mỗi điểm, các mũi tên đi vào từ bên trái và từ phía trên, và đi ra sang bên phải và xuống dưới. Vậy mỗi phân tử có hai nguyên tử hydrogen ở bên phải và ở dưới.

*(b)* Bây giờ A và B chỉ sang trái, còn C và D vẫn chỉ sang phải. Đó là LLRR DDDD, cách 3. Các vòng hai mũi tên khác là C với D, E với F, và G với H.

*(c)* Có. A đi từ 1 đến 2, G từ 2 đến 4, D từ 4 qua mép đến 3, và F từ 3 qua mép đến 1. Sau khi đảo chiều, A và D là L, còn F và G là U: LRRL DUUD, cách 9. Đó là một trong hai cách dễ bị bỏ sót.

*(d)* Bốn vòng hai mũi tên: hai hàng và hai cột. Cả tám mũi tên đều phải đảo, nên nếu chỉ dùng vòng hai mũi tên thì không thể ít hơn. Với vòng bốn mũi tên thì hai vòng là đủ: A, G, D, F rồi B, E, C, H. Một vòng thì không đủ. Một vòng không đi qua điểm nào hai lần có nhiều nhất bốn mũi tên.
:::

::: solution exr:lef-is-this-a-test
*(a)* Không. Cả hai đều đến từ phổ và từ những hằng số gần như nhau. Chúng khớp nhau chỉ chứng tỏ chúng tôi đã tính đúng. Không con số nào trong hai số ấy từng nhìn thấy nước đá.

*(b)* Nó chứng tỏ rằng nhiệt, *cùng với phép đếm các mũi tên*, khớp với phổ. Nhiệt đến từ nhiệt lượng kế, phép đếm đến từ hai quy tắc của nước đá, và phổ đến từ ánh sáng. Đây là một phép thử. Giả thiết là nước đá trong nhiệt lượng kế đã giữ lại mọi cách của nó.

*(c)* Không. Hai phép đếm chênh nhau 0,04, và như thế là một phần năm của độ không chắc chắn.

*(d)* Chẳng hạn: nước đá đã nằm nghỉ cùng một vết chất xúc tác, rồi mất trật tự trở lại mà không nhận thêm chút nhiệt nào. Hoặc một thứ nước đá trong đó mỗi nguyên tử hydrogen nằm ở chính giữa đường nối. Khi ấy chỉ có một cách.
:::

## Cho một buổi tối dài

::: hint exr:lef-count-as-mean
Ở (b), hãy đặt đường nối chung trước. Nguyên tử hydrogen của nó ở gần điểm này, tức là ở xa điểm kia. Khi ấy mỗi điểm có ba đường nối của riêng mình. Ở (c), hãy chia theo số nguyên tử hydrogen nằm gần điểm thứ nhất trong hai nguyên tử trên các đường chung.
:::

::: solution exr:lef-count-as-mean
*(a)* Bốn đường nối của điểm ấy có 16 cách đặt, và cách nào cũng hay gặp như nhau. Sáu cách hợp lệ.

*(b)* Cho nguyên tử hydrogen của đường nối chung ở gần điểm thứ nhất. Khi ấy điểm thứ nhất cần một trong ba đường riêng của nó: 3 trên 8. Điểm thứ hai cần hai trong ba: 3 trên 8. Vậy xác suất là $\tfrac38\times\tfrac38$. Nếu nguyên tử ấy ở gần điểm thứ hai thì cũng thế. Cả hai trường hợp cho $9/64$, nên trung bình của chúng cũng vậy.

*(c)* Mỗi điểm có hai đường nối của riêng mình. Nếu 0, 1 hoặc 2 nguyên tử trên các đường chung ở gần điểm thứ nhất thì 2, 1 hoặc 0 nguyên tử ở gần điểm thứ hai, và các trường hợp này có 1, 2 và 1 cách đặt. Điểm thứ nhất cần 2, 1 hoặc 0 nguyên tử từ hai đường riêng của nó, tức là 1, 2 hoặc 1 cách. Điểm thứ hai cần 0, 1 hoặc 2, lại là 1, 2 hoặc 1 cách. Tổng là $1\times1\times1 + 2\times2\times2 + 1\times1\times1 = 10$, trong $2^6 = 64$. Đó là 0,156, còn $(3/8)^2$ là 0,141.

*(d)* Trong một vòng nhỏ, hai điểm hợp lệ hay đi cùng nhau, nên phép đếm ngắn tìm được quá ít cách. Vòng càng nhỏ thì sai số càng lớn. Các con số khớp với điều đó: 2,060 cho tấm nhỏ nhất, nơi các vòng chỉ có hai điểm, rồi giảm dần về 1,54. Con số nào cũng lớn hơn 1,5.
:::

::: hint exr:lef-thin-strip
Hãy vẽ một điểm với đường nối dọc của nó. Dù chỉ theo chiều nào, mũi tên cũng rời điểm ấy ở một đầu của đường nối và đi vào ở đầu kia.
:::

::: solution exr:lef-thin-strip
*(a)* Một vào và một ra, theo chiều nào cũng thế.

*(b)* Ở mỗi điểm, một mũi tên ngang phải đi vào và một phải đi ra. Vậy mọi mũi tên ngang chạy theo cùng một chiều.

*(c)* Có 2 cách cho các mũi tên ngang của cả dải, và 2 cách cho mỗi đường nối dọc riêng rẽ: $2\times2^N$. Với một dải dài, như thế là 2 cách cho mỗi điểm.

*(d)* Không có gì sai. Mỗi điểm của dải có một vòng gồm *một* đường nối, đi từ điểm ấy về chính nó. Các vòng của một tấm lớn có ít nhất bốn điểm. Một thế giới nhỏ có mép nối liền là một thế giới khác, và chỉ khi nó lớn lên thì nó mới kể cho ta về thế giới lớn.
:::

::: hint exr:lef-how-long-to-rest
Một thừa số Boltzmann cho thời gian: $t = \qty{4000}{s}\times\exp\left[2970\,\mathrm{K}\times(1/T - 1/\qty{102}{K})\right]$. Ở (a), hãy giải ra $1/T$.
:::

::: solution exr:lef-how-long-to-rest
*(a)* Một năm có $3{,}16\times10^7$ s. $\ln(3{,}16\times10^7/4000) = 8{,}97$, vậy $1/T = 1/102 + 8{,}97/2970$ và $T = 78$ K. Nước đá có trật tự chỉ bền ở dưới 72 K, và ở đó một lần quay đã mất hơn một năm.

*(b)* Ở 72 K, một lần quay mất $4000\,\mathrm{e}^{12{,}13}$ s, tức là chừng hai mươi năm. Mười lần quay là hai trăm năm. Ở 60 K, một lần quay mất 90 000 năm, và mười lần mất một triệu năm.

*(c)* Hai trăm năm là 73 000 ngày, và mười ngày là 1/7300 của số ấy. Vậy thừa số là chừng $10^4$. Ở đây chỉ có luỹ thừa của mười là đáng kể, và nó phụ thuộc vào con số chúng tôi đoán.

*(d)* Ở 50 K, một lần quay mất $1{,}8\times10^9$ năm. Vậy từ khi các hành tinh hình thành, chỉ kịp chừng hai lần quay. Theo quy tắc của chính ta thì như thế là quá ít, nhưng cũng gần đủ. Tạp chất có thể giúp, như potassium hydroxide đã giúp. Bức xạ tạo ra các lỗi, và chúng cũng có thể giúp. Hơn nữa, quy tắc được đo ở trên 100 K. Nếu nó cong đi một chút thì thời gian đổi theo các luỹ thừa của mười.
:::

::: hint exr:lef-bump
Nhiệt của một bước nhảy là entropy của bước nhảy nhân với nhiệt độ của nó, như với việc nóng chảy. Ở (c), phần không đi vào ở cái đỉnh là phần chưa bao giờ được xếp trật tự. Ở (d), nó đã đi vào sớm hơn.
:::

::: solution exr:lef-bump
*(a)* $\qty{72}{K}\times\qty{3.37}{J/(K mol)} = 243$ J/mol.

*(b)* 82 % của số ấy, 199 J/mol.

*(c)* Cái đỉnh có $199/72 = 2{,}76$ J/(K mol). Vậy $3{,}37 - 2{,}76 = 0{,}61$ J/(K mol) đã ở lại, và $\mathrm{e}^{0{,}61/8{,}3145} = 1{,}08$ cách cho mỗi phân tử.

*(d)* Không giữ gì cả. Phần thiếu 18 %, tức là 44 J/mol, đã đi vào từng chút một ở dưới 72 K. Khi ấy đường nhiệt dung ở đó cao hơn đường của nước đá tinh khiết.

*(e)* Hãy giữ mẫu ở dưới 72 K lâu hơn rồi đo lại. Theo cách hiểu thứ nhất, cái đỉnh lớn lên theo thời gian. Theo cách hiểu thứ hai, nó dừng ở 82 %. Hoặc hãy lập cả cuốn sổ đến tận hơi nước: theo cách hiểu thứ nhất còn lại một khoảng hụt 0,61, còn theo cách hiểu thứ hai thì không còn khoảng hụt nào.
:::
