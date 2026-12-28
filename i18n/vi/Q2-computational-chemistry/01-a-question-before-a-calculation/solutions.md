---
title: Lời giải
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/solutions.md
source_hash: "e9c209b7"
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pln-total
1. Ba hạt nhân và mười electron ở xa nhau. Các đơn chất ở 25 °C là số không của các bảng nhiệt, còn ba nguyên tử tự do thì đã nằm khoảng 76 $E_\mathrm{h}$ bên dưới số không của năng lượng toàn phần.
2. $-0{,}4999 \times 2625{,}5 = \qty{-1312.5}{kJ/mol}$. Trả chừng ấy thì bạn được electron và proton ở xa nhau. Đó là năng lượng ion hoá của hydrogen.
3. "Đó là một *phép tính* tốt của mô hình này." Mô hình có tốt cho nước hay không là một câu hỏi khác, và hai con số bằng nhau không đụng đến nó.
4. Nhiều nhất là 0,005 $E_\mathrm{h}$, tức 13 kJ/mol.
:::

::: answer chk:pln-differences
1. A: một vế là ethene và một phân tử hydrogen, vế kia là ethane. B: butane ở dạng thẳng và ở dạng gập. C: cặp phân tử nước, và một phân tử nước lấy hai lần.
2. Không. Lưới điểm là một thiết lập. Lưới mịn hơn chỉ làm năng lượng nhích đi một chút, nhưng khoảng chênh giữa hai hình dạng cũng nhỏ. Hãy dùng cùng một lưới cho cả hai.
3. 0,4 $E_\mathrm{h}$ là 1050 kJ/mol. Nếu còn lại 4 thì 99,6 % đã triệt tiêu.
4. Chẳng hạn: "Kéo rời phân tử nào ra thành các nguyên tử thì tốn nhiều năng lượng hơn?" Và: "Khi phản ứng với hydrogen, tính trên mỗi mol, chất nào toả nhiều nhiệt hơn?" Cả hai câu đều có hai vế với cùng các nguyên tử.
:::

::: answer chk:pln-gas-or-bottle
1. A và D nói về một phân tử đứng yên. C và F nói về một chất khí: nhiều phân tử, mỗi phân tử một mình, ở mọi hình dạng và đang chuyển động. B và E nói về một cái chai.
2. Chất khí là trung bình của ba hình dạng, mỗi hình dạng có moment lưỡng cực riêng. Và các hạt nhân của phân tử thật thì chuyển động.
3. Hàng xóm. Một acid trong nước để lại hai ion, và nước quanh chúng quyết định nhiều hơn hẳn so với phương pháp.
4. Xem hình dạng. Chênh 0,0002 $E_\mathrm{h}$ là 0,5 kJ/mol, đúng bằng khoảng chênh giữa dạng thẳng và dạng gập. Có lẽ mỗi người có một dạng.
:::

::: answer chk:pln-is-it-enough
1. Với A và với C. Dải của A nằm trọn phía trên số không, dải của C nằm trọn phía dưới. Dải của B có số không ở bên trong.
2. $K_p = \mathrm{e}^{80/2{,}479} = 1 \times 10^{14}$. Với sai số, nó nằm từ $2 \times 10^{12}$ đến $6 \times 10^{15}$. Lần nào phản ứng cũng chạy đến cùng. Thừa số thì lớn, mà nó không quan trọng.
3. Không. 95 với 5 cần khoảng chênh $2{,}479 \times \ln 19 = \qty{7.3}{kJ/mol}$. Với 3,3 thì sẽ là 79 với 21, còn với 11,3 thì sẽ là 99 với 1.
4. "Với những câu hỏi giống câu của bạn, mà đáp án đã biết, thì sai số của nó lớn bao nhiêu?" Phương pháp tốt nhất cũng có sai số, và chỉ độ lớn của sai số mới cho biết câu trả lời của bạn có đứng vững không.
:::

::: answer chk:pln-find-the-hole
1. Sai số cho phép. Giả sử phép tính cho hiệu số 0,5 kJ/mol. Kế hoạch không cho bạn biết đó có phải là "có" không, nên bạn sẽ quyết định điều ấy sau khi đã nhìn thấy con số.
2. Đó là một mệnh lệnh cho chương trình. Nó không có dấu hỏi, không có hai vế, và không ai nói được khi nào thì nó được trả lời.
3. Dùng một phương pháp tốt hơn, và thử nó. Hoặc đổi câu hỏi thành một câu mà sai số triệt tiêu tốt hơn, chẳng hạn so hai phân tử giống nhau. Cách trung thực thứ ba là viết rằng phương pháp này không trả lời được câu hỏi.
4. Vì nếu không, sau khi chạy bạn có thể chọn giá trị đo nào khớp nhất. Với nhiều phân tử có hơn một giá trị.
:::

## Những bước đầu tiên

::: solution exr:pln-three-conversions
*(a)* $-1{,}1167 \times 2625{,}5 = \qty{-2931.9}{kJ/mol}$.

*(b)* 0,26 kJ/mol. Chữ số thập phân thứ tư đáng giá một phần tư kilôjun.

*(c)* $436/2625{,}5 = 0{,}166\,E_\mathrm{h}$.

*(d)* Chữ số thập phân thứ ba đáng giá 2,6 kJ/mol. Vậy khoảng chênh nhỏ hơn chữ số cuối cùng được in, và không ai kiểm tra được nó từ bài báo. Hãy xin năm chữ số thập phân.

*Một lỗi thường gặp.* Làm tròn số hartree trước rồi mới trừ.
:::

::: solution exr:pln-name-the-two-runs
*(a)* Một phân tử ammonia phẳng, một phân tử hình chóp. Các nguyên tử cân bằng.

*(b)* Cặp phân tử, và hai phân tử đơn lẻ. Bạn tính phân tử đơn lẻ một lần rồi lấy hai lần. Cân bằng.

*(c)* $\ce{CH2O + H2 -> CH3OH}$. Ba lần chạy, hai vế. Cân bằng: một carbon, một oxygen, bốn nguyên tử hydrogen.

*(d)* Ở đây hai con số là độ dài chứ không phải năng lượng. Không nguyên tử nào cần cân bằng, nhưng hai độ dài vẫn phải được tính theo cùng một cách. Phương pháp cho độ dài quá ngắn hoặc quá dài một lượng gần như nhau ở cả hai phân tử.

*Nhìn lại.* Hiệu số có thể là hiệu của độ dài, của góc hay của sóng. Quy tắc của @law:pln-difference vẫn còn đó, chỉ phần nói về các nguyên tử là dành riêng cho năng lượng.
:::

::: solution exr:pln-size-of-a-vibration
*(b)* Tổng của các sóng là 9100 cm⁻¹. Đó là $9{,}1 \times 11{,}96 = \qty{108.8}{kJ/mol}$, và một nửa của nó là 54,4 kJ/mol hay 0,0207 $E_\mathrm{h}$. Vậy đoán 50 là đúng nhất.

*(c)* Nó là ba phần của 10 000 trong năng lượng toàn phần, và gấp 14 lần khoảng chênh 4 kJ/mol.

*(d)* Khi hai vế có các dao động gần như nhau, như với hai hình dạng của một phân tử. Khi có liên kết hình thành hay bị cắt thì không được.
:::

::: solution exr:pln-read-the-file
*(a)* Không có gì đổi. Phân tử đứng ở chỗ khác, mà khoảng không thì đâu cũng như nhau. Chỉ hình vẽ trên trang đổi.

*(b)* Năng lượng đi xuống, đến −76,05713 $E_\mathrm{h}$. Mô hình đã đổi, câu hỏi thì không.

*(c)* Năng lượng đổi. Đây là một hạt khác, nước thiếu mất một electron. Câu hỏi đã đổi.

*(d)* Năng lượng đổi, và không có lời cảnh báo nào. Chương trình đọc các con số là ångström, nên liên kết nào cũng dài gấp 1,89 lần. Chúng tôi nghĩ đây là một trong những lỗi hay gặp nhất của người mới học, và chỉ cần nhìn hình vẽ phân tử là thấy ngay.

*(e)* Không có gì đổi, và giờ trang giấy nói một điều không đúng. Con số thuộc về một phân tử đứng yên.
:::

::: solution exr:pln-one-wrong-unit
*(a)* A: 2,81. B: 2,81. C: 0,67 nếu để nguyên. D: $0{,}0291 \times 96{,}485 = 2{,}81$.

*(b)* C sai. Con số ấy tính theo kcal/mol: $0{,}67 \times 4{,}184 = 2{,}80$.

*(c)* Theo B: $2\,\mathrm{e}^{-2{,}81/2{,}479} = 0{,}644$, tức 39 %. Theo C: $2\,\mathrm{e}^{-0{,}67/2{,}479} = 1{,}526$, tức 60 %. Đó không phải lỗi nhỏ. Nó biến "phần lớn thẳng" thành "phần lớn gập".

*Một lỗi thường gặp.* Bỏ con số lạc loài đi rồi lấy trung bình của những số còn lại. Trước hết hãy hỏi nó từ đâu ra.
:::

## Hai ý tưởng, hoặc một đồ thị

::: solution exr:pln-factor-both-ways
*(a)* Từ $f = \mathrm{e}^{\delta/RT}$, lấy logarit hai vế: $\ln f = \delta/RT$. Vậy $\delta = RT \ln f$.

*(b)* $2{,}479 \times 0{,}693 = \qty{1.72}{kJ/mol}$.

*(c)* Năng lượng Gibbs của các bước cộng lại, nên sai số cũng vậy: 6 kJ/mol. Thừa số là $\mathrm{e}^{6/2{,}479} = 11$. Riêng mỗi bước có thừa số 3,35, và $3{,}35 \times 3{,}35 = 11$. Sai số thì cộng, thừa số thì nhân.

*(d)* Ở 500 K, $RT = \qty{4.157}{kJ/mol}$, nhân với 2,303 được 9,6 kJ/mol.
:::

::: solution exr:pln-three-gaps
*(a)* Các dải chạy từ 4 đến 20, từ 1 đến 5 và từ −2 đến 14.

*(b)* Với cặp 1 và cặp 2. Dải thứ ba có số không ở bên trong.

*(c)* Phần của B là $\mathrm{e}^{-\Delta/RT}/(1 + \mathrm{e}^{-\Delta/RT})$.

| Cặp | Phần nhỏ nhất của B | Phần lớn nhất của B |
| --- | --- | --- |
| 1 | 0,03 % | 17 % |
| 2 | 12 % | 40 % |
| 3 | 0,4 % | 69 % |

*(d)* Về phần của mỗi dạng, cặp 3 được lợi nhiều nhất, rồi đến cặp 2. Về dấu, chỉ cặp 3 cần giúp. Dấu của hai cặp kia đã rõ, dù sai số của phương pháp ở cặp 1 là 8 kJ/mol.

*Nhìn lại.* Cặp 1 có cùng sai số với cặp 3 mà câu trả lời lại chắc chắn. Riêng sai số của một phương pháp thì không quyết định gì cả.
:::

::: solution exr:pln-one-atom-in-gas
*(a)* Bên trái là một hộp chỉ có các nguyên tử argon ở xa nhau. Bên phải là một hộp nước có một nguyên tử argon trong đó. Ở bên phải bạn cần ít nhất vài trăm phân tử nước, hoặc một thứ gì đó thay cho chúng.

*(b)* $\Delta G_\text{hoà tan} = G(\text{argon trong nước}) - G(\text{argon trong khí})$. Chương trình đã có một phần của số hạng thứ hai: năng lượng của nguyên tử khi không kể chuyển động.

*(c)* Chẳng hạn: "Bạn hỏi mình ra biển thì bạn thấy dễ chịu hơn bao nhiêu, mà chỉ cho mình ngắm bạn trong phòng bạn." Câu trả lời nói về nước cũng nhiều như về nguyên tử. Nước phải mở ra một cái lỗ, và sau đó các phân tử quanh lỗ nằm khác đi.

*(d)* Các nồng độ. Năng lượng Gibbs của một chất phụ thuộc vào việc nó được trải loãng đến đâu. Nếu khí và dung dịch có cùng số mol trong một lít thì ra một con số. Nếu khí ở 1 bar và dung dịch ở 1 mol/L thì ra con số khác. Chương 8 nói rõ nó dùng cách nào.
:::

::: solution exr:pln-paragraph-with-holes
*(a)* Bộ hàm: "Bộ hàm nào, và có dùng chung cho cả hai không?" Đơn vị: "6,2 cái gì?" Loại năng lượng: "Đây là $E$, $\Delta H$ hay $\Delta G$? Bạn viết 25 °C, vậy chuyển động được đưa vào ở chỗ nào?" Nước: "Mô hình nước nào, hay bao nhiêu phân tử nước?"

*(b)* Không có đơn vị thì con số vô dụng, vì không ai phân biệt được 6,2 kJ/mol với 6,2 kcal/mol. Không biết loại năng lượng thì không so được nó với thứ gì. Thiếu bộ hàm và thiếu mô hình nước thì khó lặp lại, và sai số trở thành không rõ.

*(c)* Chẳng hạn: "Hình dạng của cả hai phân tử được tối ưu hoá bằng B3LYP-D4/cc-pVTZ trong pha khí. $\Delta G$ ở 25 °C và 1 bar được tính từ các dao động theo cùng phương pháp. Phần thay đổi do nước được cộng thêm nhờ một môi trường trơn có hằng số điện môi 78,4. Sản phẩm nằm thấp hơn chất đầu 6,2 kJ/mol về $\Delta G$." Đoạn này dài hơn khoảng hai mươi từ.
:::

::: solution exr:pln-eight-digits
*(a)* Nó loại trừ một công thức tích phân sai trong một chương trình, một hằng số sai trong một chương trình, và một phép tính dừng quá sớm ở một chương trình. Nó không loại trừ một phương pháp dở, một bộ hàm quá nhỏ, hay một phân tử có hình dạng sai. Những thứ này đi vào cả hai chương trình theo cùng một cách.

*(b)* Hai chương trình là một điểm, lệch khỏi tâm. Với bộ hàm khác chúng lại là một điểm, ở chỗ khác. Khoảng cách *giữa hai chương trình* cả hai lần đều bằng không, còn khoảng cách đến tâm thì không.

*(c)* Chẳng hạn: "Ít nhất một trong hai đang làm điều khác với điều người dùng tưởng, ở phương pháp, ở bộ hàm hay ở một giá trị mặc định."

*(d)* Phần tính toán, và việc người thứ hai đã gõ cùng một đầu vào. Chữ "kết quả" hứa nhiều hơn thế.
:::

::: solution exr:pln-hidden-question
*(a)* "Với cùng số nguyên tử, ở thể khí, chất nào có năng lượng thấp hơn?" Hai công thức bằng nhau, nên hai năng lượng là đủ. Muốn có nhiệt ở 25 °C thì bạn cộng thêm chuyển động của các hạt nhân.

*(b)* Không có phương trình nào biến chất này thành chất kia, nên câu hỏi ngắn không có câu trả lời. Những câu dài có thể là: "Kéo rời chất nào ra thành các nguyên tử thì tốn nhiều năng lượng hơn?" hoặc "Chất nào khó cháy hơn?" Câu nào cũng cần hơn hai năng lượng.

*(c)* "Ở đâu?" là câu hỏi bị giấu. Trong pha khí và trong nước, hai câu trả lời khác nhau. Mỗi câu là hiệu của hai lần chạy, và cặp thứ hai cần một mô hình của nước.

*(d)* "Bền so với cái gì, và trong thời gian nào?" Nước nằm thấp hơn nhiều, nên hỗn hợp không bền so với nước. Ở nhiệt độ phòng bạn không thấy gì xảy ra, vì đường đi phải vượt một con đèo. Chỉ một tia lửa là đủ, và khi ấy bình nổ. Không ai nên làm hỗn hợp này ở nhà. Hai năng lượng cho bạn biết phần thứ nhất. Phần thứ hai là câu hỏi về độ cao của con đèo.
:::

## Cho một buổi tối dài

::: hint exr:pln-share-to-five
Lấy đạo hàm của $x$ theo $\Delta$, và viết kết quả qua $x$ và $1 - x$. Với *(c)*, giải công thức của $x$ để tìm $\Delta$.
:::

::: solution exr:pln-share-to-five
*(a)* Đặt $u = \mathrm{e}^{\Delta/RT}$, vậy $x = 1/(1 + u)$ và $1 - x = u/(1 + u)$. Đạo hàm là
$$ \frac{\mathrm{d}x}{\mathrm{d}\Delta} = -\frac{1}{(1 + u)^2} \cdot \frac{u}{RT} = -\frac{x(1 - x)}{RT}. $$
Nhân với $\delta$, ta được mức thay đổi của phần ấy.

*(b)* Tích $x(1 - x)$ lớn nhất ở $x = \tfrac12$, nơi $\Delta = 0$. Ở đó nó bằng một phần tư. Vậy $0{,}05 = \tfrac14\,\delta/RT$, và $\delta = 0{,}2 \times 2{,}479 = \qty{0.50}{kJ/mol}$.

*(c)* Với 10 kJ/mol thì $x = 0{,}0174$. Khoảng chênh ứng với $x = 0{,}0674$ là $\Delta = RT\ln(0{,}9326/0{,}0674) = \qty{6.5}{kJ/mol}$. Vậy khoảng chênh được phép tụt 3,5 kJ/mol. Công thức của (a) sẽ cho phép 7,2. Nó lấy độ dốc ở 10 kJ/mol cho cả quãng đường, mà trên quãng đường ấy độ dốc tăng gần bốn lần.

*(d)* Khi có bạn sinh đôi, $x = 2/(2 + u)$ và đạo hàm vẫn thế, $-x(1 - x)/RT$. Chỗ dốc nhất vẫn là $x = \tfrac12$, giờ ở $\Delta = RT\ln 2 = \qty{1.7}{kJ/mol}$, và giới hạn vẫn là 0,50 kJ/mol.

*Nhìn lại.* Nửa kilôjun nhỏ hơn mức mà phần lớn các phương pháp hứa. Vậy những phần gần một nửa là điều khó nhất mà bạn có thể đòi ở một phép tính.
:::

::: hint exr:pln-hot-enough
Giải $\mathrm{e}^{\delta/RT} = 2$ để tìm $T$. Với *(d)*, viết số mũ thành tổng của hai số hạng. Chỉ một số hạng có $T$.
:::

::: solution exr:pln-hot-enough
*(a)* $T = \delta/(R\ln 2) = 4000/(8{,}314 \times 0{,}6931) = \qty{694}{K}$, khoảng 420 °C.

*(b)* $RT = \qty{0.640}{kJ/mol}$, và thừa số là $\mathrm{e}^{6{,}25} \approx 520$.

*(c)* Đúng ở chỗ cùng một sai số trong $\Delta G$ gây ra thừa số nhỏ hơn. Sai ở chỗ coi sai số giữ nguyên. Phần $T\Delta S$ lớn lên theo nhiệt độ, và sai số của nó cũng vậy. Bản thân chất cũng thay đổi khi nóng: nhiều hình dạng hơn, chuyển động rộng hơn, những phản ứng khác.

*(d)* Sai số của $\Delta G$ là $4000 + 8T$ theo J/mol, vì cả hai cùng đẩy nó lên. Vậy số mũ là $4000/RT + 8/R$. Khi nóng lên, số hạng thứ nhất rơi về không. Số hạng thứ hai là $8/8{,}314 = 0{,}962$ và ở lại. Thừa số tiến gần đến $\mathrm{e}^{0{,}962} = 2{,}6$ và không bao giờ xuống dưới đó.

*Nhìn lại.* Làm lạnh khiến sai số của enthalpy nặng thêm. Làm nóng không chữa được sai số của entropy.
:::

::: hint exr:pln-what-cancels-in-water
Từ các nguyên tử đo được, đi xuống 927 kJ/mol. Rồi trừ các giá trị tính được cho các giá trị thật, từng dòng một, và chỉ sau đó mới lấy hiệu của hai sai số.
:::

::: solution exr:pln-what-cancels-in-water
*(a)* $927/2625{,}5 = 0{,}3531$, vậy phân tử nằm ở $-76{,}1093 - 0{,}3531 = -76{,}4624\,E_\mathrm{h}$.

*(b)* Các nguyên tử: $-75{,}8188 + 76{,}1093 = 0{,}2905\,E_\mathrm{h}$, tức cao hơn 763 kJ/mol. Phân tử: $-76{,}0670 + 76{,}4624 = 0{,}3954\,E_\mathrm{h}$, tức cao hơn 1038 kJ/mol. Vậy phân tử được giữ lại yếu hơn $651{,}8 - 927 = \qty{-275}{kJ/mol}$, sai 30 %.

*(c)* 763 trong 1038 kJ/mol đã triệt tiêu, chưa đến ba phần tư một chút. Sai số nửa phần trăm trong năng lượng toàn phần đã thành sai số 30 % trong hiệu số.

*(d)* Hai hình dạng của ethanol có cùng các liên kết. Ở đây một vế có hai liên kết còn vế kia không có liên kết nào. Mỗi liên kết là một cặp electron trong một căn phòng nhỏ, và Hartree-Fock không cho hai electron ấy tránh nhau. Các nguyên tử tự do không có hai cặp này, nên phía chúng chẳng có gì để triệt tiêu sai số ấy. Cộng thêm 50 kJ/mol của chuyển động thì sai số là 33 %, và kết luận vẫn thế.

*Nhìn lại.* Sai số triệt tiêu tốt đến đâu là tuỳ hai vế giống nhau đến đâu. Chương 2 biến điều này thành một quy tắc để chọn phương trình.
:::

::: hint exr:pln-a-page-of-your-own
Hãy bắt đầu từ một điều bạn đã thấy, chứ không phải từ một điều bạn nghĩ là chương trình làm được. Rồi hãy xem phần 3.
:::

::: solution exr:pln-a-page-of-your-own
Không có câu trả lời duy nhất. Đây là một con đường.

*Lần thử đầu.* "Vì sao đường tan nhanh hơn trong trà nóng?" Hai vế là trà nguội và trà nóng. Đến phần 3 thì nó đổ vỡ: tan là một tinh thể mất dần bề mặt, với một chất lỏng chảy qua bên cạnh. Không mô hình vài phân tử nào có dòng chảy.

*Lần thử thứ hai.* "Trong tinh thể, một phân tử đường giữ hàng xóm của nó mạnh đến đâu, so với nước?" Câu này có hai vế, nhưng mô hình cần một tinh thể và một chất lỏng. Đó là câu hỏi cho Chương 8 và Chương 9, và cho những người có nhiều thời gian.

*Lần thử thứ ba.* "Trong pha khí, nhóm $\ce{O-H}$ nào của glucose giữ một phân tử nước mạnh nhất?" Giờ hai vế là những cặp hai phân tử, và các nguyên tử cân bằng. Đáp án đã biết để thử có thể là cặp hai phân tử nước.

*Cái đã mất.* Hãy nhìn câu hỏi thứ nhất và câu thứ ba. Câu thứ ba trả lời được, và nó không trả lời cho câu thứ nhất. Nhận ra điều này đáng giá hơn cả phép tính.
:::
