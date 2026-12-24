---
title: Lời giải
source: content/F5-programming-and-data-for-chemists/01-hello-water/solutions.md
source_hash: 01598a93
translator: agent:vi-2026-12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:a-program-is-a-recipe
1. A in ra 3, B in ra `2+2`, C in ra `22`, và D in ra 32. Trong B, dấu ngoặc kép làm nên một xâu, và xâu thì không được tính. Trong C, hai xâu được nối vào nhau. Trong D, cái hộp nhận giá trị mới trước khi được dùng.
2. Tên thành `"CH4"`, dòng của oxygen thành `carbon := 12.011`, và phép cộng thành `carbon + 4*hydrogen`. Chương trình in ra 16.043.
3. `atoms` là `int`, còn `hydrogen` là `float64`. Người bạn ấy viết `mass := float64(atoms) * hydrogen`.
4. Chương trình giữ đúng các quy tắc của Go, và nó sẽ khởi động. Bạn chưa biết phép cộng ấy có đúng là phép cộng cho câu hỏi của bạn hay không.
:::

::: answer chk:one-letter-at-a-time
1. `C`, `8`, `H`, `9`, `N`, `O`, `2`. Có bảy kí tự và bảy token, vì ở đây không token nào có hơn một kí tự.
2. `NaCl` cho `Na`, `Cl`. `NACL` cho `N`, `A`, `C`, `L`. `nacl` cho bốn mảnh, vì mỗi chữ thường đứng đó mà không có chữ hoa. `Cut` không hỏi một mảnh có phải là nguyên tố hay không.
3. Đầu tiên là 0, rồi 6, rồi $6 \times 10 + 0 = 60$.
4. Chỉ với `CaO`. Kí hiệu cuối của nó có một chữ cái, và chương trình đi tìm một chữ thường ở sau chỗ kết thúc của dòng chữ. Trong `CO2`, sau chữ O có một chữ số, còn trong `NaCl`, chữ cái cuối đã thuộc về một kí hiệu.
:::

::: answer chk:the-pile-of-open-brackets
1. C sai. Chữ O bị ghi vào danh sách bên dưới. Quy tắc 4 nói: cộng vào danh sách *trên cùng*.
2. Một. Lúc ấy dấu ngoặc đã đóng. Trong danh sách có N 2, H 8, và đến cuối còn có thêm C 1, O 3.
3. Ba danh sách, và một danh sách.
4. Công thức nào không có ngoặc cũng được: $\ce{H2O}$, $\ce{CO2}$, đường ăn $\ce{C12H22O11}$, baking soda $\ce{NaHCO3}$, đá phấn $\ce{CaCO3}$. Vậy căn bếp hầu như chẳng bao giờ cho bạn thấy lỗi ấy.
:::

::: answer chk:a-dot-and-two-bytes
1. A có 3 kí tự và 3 byte, B có 12 và 13, C có 4 và 5, D có 2 và 3.
2. H 20, và O $3 + 10 = 13$.
3. Đếm byte. Mỗi dấu chấm giữa dòng có hai byte và là một kí tự, nên 200 dấu chấm làm dư ra 200.
4. Số 2 nhỏ chiếm ba byte, còn số 2 thường chỉ chiếm một. `H₂O` có ba kí tự và 5 byte.
:::

::: answer chk:when-the-input-is-wrong
1. D tệ nhất, rồi đến A, B và C. Một câu trả lời như "error 22" làm bạn dừng lại, và bạn đi tìm chỗ sai. Một khối lượng sai mà trông như đúng thì đi thẳng vào sổ tay của bạn.
2. Với `Oh`: vị trí 1, gặp "Oh", không phải là nguyên tố, kèm câu hỏi có phải bạn định viết "OH". Với `CaOH)2`: vị trí 5, gặp dấu đóng ngoặc, nhưng không có ngoặc nào đang mở. Với `[Co(NH3)6]Cl3`: vị trí 1, gặp "[", mà chương trình chỉ đọc ngoặc tròn.
3. Không. Nó đọc ra nitrogen monoxide (nitơ monoxit) với 30,006 g/mol, và đó là một công thức đúng. Bạn cần một thông tin thứ hai trong danh sách, chẳng hạn khối lượng hoặc số hiệu của nguyên tố, rồi so hai thứ với nhau.
4. Số 0 làm cho tổng quá nhỏ, và kết quả trông giống mọi kết quả khác. Một danh sách chạy được đến cuối mà bên trong có một con số sai thì tệ hơn một danh sách dừng lại. Chương trình có thể sang dòng tiếp theo và nói nó đã bỏ lại dòng nào.
:::

## Những bước đầu tiên

::: answer exr:hlo-read-eight-lines
(a) 3. (b) 6. (c) Không. Nó đếm số chữ hoa trong dòng chữ.
:::

::: solution exr:hlo-read-eight-lines
(a) Trong `C6H12O6`, hộp `n` tăng lên ở C, ở H và ở O, và giữ nguyên ở mỗi chữ số. Cuối cùng nó là 3.

(b) Các chữ hoa của `CH3COOH` là C, H, C, O, O, H. Vậy chương trình in ra 6, dù chỉ có ba nguyên tố.

(c) Mỗi kí hiệu có đúng một chữ hoa, nên chương trình đếm xem có bao nhiêu kí hiệu *đứng trong dòng chữ*. Số này chỉ bằng số nguyên tố khi không kí hiệu nào xuất hiện hai lần. Ví dụ đầu tiên khớp là do may, và một bài kiểm thử chỉ có một ví dụ đã không tìm ra điều đó.
:::

::: answer exr:hlo-three-salts
(a) 138,204 g/mol. (b) 132,134 g/mol. (c) 310,174 g/mol.
:::

:::: solution exr:hlo-three-salts
(a) Không có ngoặc, nên từ đầu đến cuối chồng chỉ có một danh sách: K 2, C 1, O 3. Khối lượng là $2 \times 39{,}098 + 12{,}011 + 3 \times 15{,}999 = 138{,}204$.

(b) @fig:hlo-answer-pile có sáu trạng thái. Kết quả cuối là N 2, H 8, S 1, O 4, và khối lượng là $2 \times 14{,}007 + 8 \times 1{,}008 + 32{,}06 + 4 \times 15{,}999 = 132{,}134$.

::: figure fig:hlo-answer-pile {fig=f5-01-answer-pile width=1}
Chồng danh sách của $\ce{(NH4)2SO4}$, mỗi bước một trạng thái.
:::

(c) Ca 3 nằm ở dưới. Phần trong ngoặc cho P 1 và O 4 ở trên, và số 2 biến chúng thành P 2 và O 8. Khối lượng là $3 \times 40{,}078 + 2 \times 30{,}974 + 8 \times 15{,}999 = 310{,}174$.
::::

::: answer exr:hlo-count-bytes
(a) 5 và 5. (b) 10 và 11. (c) 15 và 16. (d) 5 và 6.
:::

::: solution exr:hlo-count-bytes
Hãy đếm kí tự trước, và đừng quên các dấu ngoặc và dấu cách. Rồi cộng thêm một cho mỗi dấu có hai byte. Trong (b) và (c) đó là dấu chấm, trong (d) là dấu °. Số phân tử nước không quan trọng: `12` là hai kí tự và hai byte, giống như hai chữ số bất kì.
:::

::: answer exr:hlo-which-is-legal
(a) `MgCL2` ở vị trí 4 và `CaOH)2` ở vị trí 5. (b) Ca 1, O 1, H 2, với 58,093 g/mol. (c) Điện tích không triệt tiêu nhau. (d) Không.
:::

::: solution exr:hlo-which-is-legal
(a) Trong `MgCL2`, chữ C là carbon, và ở vị trí 4 có chữ L, không phải là nguyên tố nào. Trong `CaOH)2`, một dấu ngoặc đóng lại ở vị trí 5, mà trước đó không có ngoặc nào mở. Ba dòng chữ kia được đọc mà không có lời nào, kể cả `He(LiNe)2`, thứ mà không ai tìm thấy trong cái lọ nào.

(b) Số 2 đứng sau H và chỉ đếm H. Vậy $40{,}078 + 15{,}999 + 2 \times 1{,}008 = 58{,}093$. Khối lượng đúng là 74,092.

(c) Trong $\ce{Ca(OH)2}$, một $\ce{Ca^2+}$ đứng cạnh hai $\ce{OH-}$, và các điện tích triệt tiêu nhau. Với `CaOH2`, bạn có một nguyên tử calcium, một oxygen và hai hydrogen. Dùng một $\ce{Ca^2+}$ và một $\ce{OH-}$ thì thừa ra một điện tích dương, và còn một nguyên tử hydrogen không thuộc về đâu cả. Ai vẽ các ion ra thì thấy ngay.

(d) Trong cả hai trường hợp, chất bột đều trắng, vì đó là cùng một chất bột. Chương trình không nhìn thấy nó, và cũng không cộng điện tích. Vậy người biết trong lọ có gì phải tìm ra lỗi.
:::

## Thêm một ý nữa

::: answer exr:hlo-largest-ten
(a) `(H9999)999` hoặc `(H999)9999`, với 9 989 001 nguyên tử. (b) `H999999999`, với 999 999 999 nguyên tử. (c) Khoảng $2 \times 10^{18}$ ion. Công thức kia còn cách rất xa.
:::

::: solution exr:hlo-largest-ten
(a) Hai dấu ngoặc và một chữ cái chiếm ba kí tự, còn lại bảy kí tự cho các chữ số. Hai con số nhân với nhau. Với bốn và ba chữ số, bạn được $9999 \times 999 = 9\,989\,001$. Nếu chia bảy chữ số thành sáu và một thì chỉ được $999\,999 \times 9 = 8\,999\,991$. Tích lớn nhất khi hai con số dài gần bằng nhau. Nếu dùng cả dấu chấm, bạn được thêm một nguyên tử: `H·9999H999` có mười kí tự và đếm $1 + 9999 \times 999 = 9\,989\,002$.

(b) Một chữ cái và chín chữ số: 999 999 999, gấp một trăm lần so với (a). Chương trình của chúng ta từ chối công thức này, vì giới hạn của nó là sáu chữ số.

(c) $\qty{0.1}{mg} = \qty{1e-4}{g}$, và $10^{-4}/58{,}44 = 1{,}7 \times 10^{-6}$ mol. Đó là $1{,}0 \times 10^{18}$ đơn vị, mỗi đơn vị có hai ion, vậy khoảng $2 \times 10^{18}$ ion. Công thức lớn nhất ở (a) nhỏ hơn 200 nghìn triệu lần. Công thức không đếm số ion trong một hạt muối, và chưa bao giờ người ta định dùng nó vào việc đó. Nó đếm những gì có trong một đơn vị.
:::

::: answer exr:hlo-square-brackets
(a) Quy tắc 5 và 6 phải nêu tên cả hai loại ngoặc. (b) Phải làm thêm mới nhận ra: chương trình phải ghi lại loại ngoặc nào đã mở. (c) 267,469 g/mol.
:::

::: solution exr:hlo-square-brackets
(a) Quy tắc 5: "Dấu mở ngoặc, `(` hoặc `[`: đặt một danh sách mới, còn trống, lên trên." Quy tắc 6: "Dấu đóng ngoặc, `)` hoặc `]`: nhấc danh sách trên cùng ra, và cộng nó vào danh sách bên dưới, bao nhiêu lần thì số của nó cho biết." Quy tắc 3 vốn đã nói "sau dấu đóng ngoặc", và bây giờ câu ấy chỉ cả hai loại.

(b) Với những quy tắc này, chương trình đọc `[Co(NH3]6)Cl3` mà không nói gì. Nó coi `]6` là chỗ đóng của ngoặc tròn, và thậm chí còn cho khối lượng đúng. Nhưng dòng chữ thì sai, và với một công thức khác, kết quả cũng sẽ sai. Vì vậy trên chồng, bên cạnh mỗi danh sách, bạn cần ghi dấu ngoặc đã mở ra nó. Khi một dấu ngoặc đóng lại, hãy so: `[` thì chờ `]`. Nếu là loại kia, hãy nói vị trí của cả hai.

(c) Co 1, N 6, H 18, Cl 3: $58{,}933 + 6 \times 14{,}007 + 18 \times 1{,}008 + 3 \times 35{,}45 = 267{,}469$.
:::

::: answer exr:hlo-charges
(a) S 1 và O 42. (b) `^` chỉ có một lần, ở cuối. Sau nó là các chữ số rồi `+` hoặc `-`. (c) Có, chữ số thập phân thứ ba thay đổi một đơn vị.
:::

::: solution exr:hlo-charges
(a) Các chữ số sau O được đọc thành một số, 42. Dòng chữ không nói số nguyên tử kết thúc ở đâu và điện tích bắt đầu ở đâu. `SO42-` có thể là 4 nguyên tử với điện tích 2−, hoặc 42 nguyên tử với điện tích 1−. Điều gì không có trong dòng chữ thì không quy tắc nào tìm ra được. Bạn chỉ có thể đoán từ vốn hoá học của mình.

(b) "*Dấu `^`:* có nhiều nhất một lần, đứng sau nhóm cuối cùng, khi không ngoặc nào đang mở. Sau nó là các chữ số hoặc không có chữ số nào, rồi `+` hoặc `-`, và sau đó không còn gì. Các chữ số là độ lớn của điện tích; nếu không có chữ số thì độ lớn là 1." Kết quả vào một hộp riêng thuộc kiểu `int`, chứ không vào danh sách nguyên tử. Khi ấy `Na^+` là +1, và `SO4^2-` là −2.

(c) Các nguyên tử có khối lượng 96,056 g/mol. Hai mol electron thêm vào $2 \times 0{,}000549 = \qty{0.0011}{g}$, nên ion có 96,057. Chữ số thập phân thứ ba của tổng thay đổi một đơn vị. Khi làm việc với cân, điều đó không quan trọng. Nguyên tử khối của lưu huỳnh còn để ngỏ 0,02, tức là gấp khoảng 20 lần hai electron ấy. Với khối lượng của một ion đơn lẻ trong máy khối phổ, nơi mỗi nguyên tử là một đồng vị đã biết, thì chúng có quan trọng.
:::

::: answer exr:hlo-off-by-seventeen
(a) 0; 17,007; 17,007 và 34,014: các bội số nguyên của khối lượng OH. (b) Anh ấy bỏ quên con số sau dấu ngoặc. (c) 114,095. (d) Mọi công thức không có con số nào sau dấu ngoặc.
:::

::: solution exr:hlo-off-by-seventeen
(a) Hiệu số bằng 0, 1, 1 và 2 lần 17,007, mà $15{,}999 + 1{,}008 = 17{,}007$. Số lần luôn ít hơn con số sau dấu ngoặc một đơn vị.

(b) Chương trình của anh ấy nhấc danh sách trên cùng ra khỏi chồng và cộng nó một lần, bất kể sau đó là số nào. Nó thiếu nửa sau của quy tắc 6, "bao nhiêu lần thì số của nó cho biết".

(c) Thiếu một nhóm $\ce{NH4}$, nặng $14{,}007 + 4 \times 1{,}008 = 18{,}039$. Vậy nó in ra $132{,}134 - 18{,}039 = 114{,}095$.

(d) Những công thức không có ngoặc, như `NaOH`, và những công thức có ngoặc mà sau ngoặc không có số. Hai cái chai hôm qua chắc thuộc loại này. Một bài kiểm thử phải chứa trường hợp có thể sai.

Nhìn vào hiệu số, chứ không chỉ nhìn hai con số, là một thói quen tốt. Số 17,007 cho biết mảnh nào đã mất.
:::

::: answer exr:hlo-ten-labels
(a) `NaHC03`, vị trí 5: một số bắt đầu bằng 0. `Ca(OH2`, vị trí 3: một dấu ngoặc không bao giờ được đóng. (b) Đó là số không đứng vào chỗ của chữ O. (c) Na 1, H 1, C 3, với 60,031 g/mol.
:::

::: solution exr:hlo-ten-labels
(a) Trong nhãn `NaHC03`, sau chữ C có chữ số 0. Một số đếm bắt đầu bằng một chữ số từ 1 đến 9, vậy ở đây đáng lẽ phải là thứ khác: một kí hiệu, hoặc chỗ kết thúc. Trong nhãn `Ca(OH2`, một dấu ngoặc mở ra ở vị trí 3, và dòng chữ hết trước khi nó được đóng.

(b) Trên nhiều bàn phím, O và 0 nằm cạnh nhau, và trong nhiều kiểu chữ chúng trông gần như nhau. Chương trình đọc chữ từ ảnh chụp cũng hay lẫn hai kí tự này. Người gõ đã đọc ra điều mình muốn viết.

(c) Chương trình dễ dãi coi 03 là 3 và gán nó cho carbon: $22{,}990 + 1{,}008 + 3 \times 12{,}011 = 60{,}031$. Khối lượng đúng là 84,006, và cả ba nguyên tử oxygen đã biến mất. Không có thông báo nào, chỉ có một con số trông như mọi con số khác.
:::

::: answer exr:hlo-smallest-counterexample
(a) A: `(H)2`, bốn kí tự. B: bất kì kí hiệu nào có hai chữ cái, như `He`. C: bất kì kí hiệu nào có một chữ cái, như `C`. (b) Chẳng hạn $\ce{Ca(OH)2}$, $\ce{NaCl}$ và $\ce{H2O}$. (c) Ở hình vẽ.
:::

::: solution exr:hlo-smallest-counterexample
(a) Với A, câu trả lời tuỳ thuộc vào cách bạn hiểu quy tắc sai. Nếu chương trình tìm nguyên tử đứng ngay trước con số thì trong `(H)2` nó chỉ thấy một dấu ngoặc và không có gì để nhân. Nếu nó lùi về nguyên tử gần nhất thì `(H)2` ra đúng, và trong ngoặc bạn cần thêm một nguyên tử nữa: `(HO)2`, năm kí tự, cho H 1, O 2 thay vì H 2, O 2.

Với B, hai kí tự là đủ: `He` thành H. Với C, một kí tự là đủ. Vòng lặp qua `C` kết thúc trước khi kịp bắt đầu, và chương trình không tìm thấy gì cả.

(b) A: vôi tôi. B: muối ăn, thành N 1, C 1. C: nước, bị mất oxygen. Carbon dioxide không làm lộ ra C, vì nó kết thúc bằng một con số.

(c) Chương trình tin là có một calcium, một oxygen và hai hydrogen, 58,093 g/mol. Hình vẽ đúng có một $\ce{Ca^2+}$ và hai $\ce{OH-}$. Nhìn hình vẽ, bạn thấy ngay là thiếu một oxygen. Khối lượng tự nó trông như một khối lượng bình thường, nếu bạn không biết số đúng. Chất bột thì vẫn như thế, dù chương trình của bạn nói gì.
:::

## Xa hơn một bước

::: hint exr:hlo-grammar
Trong (a), hãy thay từ đứng bên trái nhất trong những từ còn thay được. Trong (c), hãy hỏi xem cái gì đang phải chờ trong lúc bạn làm việc bên trong một cặp ngoặc.
:::

::: answer exr:hlo-grammar
(a) Xem lời giải. (b) Dòng thứ hai, thứ nhất, thứ nhất và thứ ba. (c) Những cái đĩa chồng lên nhau. (d) Thêm lựa chọn thứ ba vào dòng cuối.
:::

::: solution exr:hlo-grammar
(a) Mỗi lần thay một từ. Ở hai dòng cuối, chúng tôi thay cùng lúc hai rồi ba từ, cho đỡ tốn chỗ:

```text
formula
group
part part
symbol part
Ca part
Ca ( group ) number
Ca ( part part ) number
Ca ( symbol symbol ) number
Ca ( O H ) 2
```

(b) `Ca()2`: một nhóm có ít nhất một phần, nên cặp ngoặc rỗng không phải là một phần (dòng thứ hai). `·H2O`: công thức bắt đầu bằng một nhóm chứ không bắt đầu bằng dấu chấm (dòng thứ nhất). `2H2O`: con số đứng trước một nhóm chỉ có ở sau dấu chấm (dòng thứ nhất). `Ca(OH·H2O)`: trong ngoặc là một nhóm, mà nhóm thì không có dấu chấm (dòng thứ ba).

(c) Những cái đĩa. Mỗi lần các dòng đi thêm một vòng tròn, trên chồng có thêm một danh sách. Không có vòng tròn ấy thì một cái đĩa là đủ.

(d) Dòng thứ ba mới là

```text
part    → symbol ⟨number⟩   or   "(" group ")" ⟨number⟩   or   "[" group "]" ⟨number⟩
```

Mỗi lựa chọn có cặp ngoặc của riêng nó, nên không dựng được `[Co(NH3]6)Cl3`. Ba dòng này nói gọn lại điều mà sáu quy tắc không nói: những dòng chữ nào được phép.
:::

::: hint exr:hlo-share-of-water
Nước là phần nằm giữa hai khối lượng. Trong (c), hãy lấy 100 g tinh thể hoặc một mol tinh thể, và đổi phần mất đi thành số mol nước.
:::

::: answer exr:hlo-share-of-water
(a) 36,08 phần trăm. (b) 51,17 và 55,91 phần trăm. (c) Bốn trong năm phân tử. Còn lại $\ce{CuSO4.H2O}$.
:::

::: solution exr:hlo-share-of-water
(a) Hãy gọi chương trình với cả công thức, rồi với phần đứng trước dấu chấm. Lấy hiệu số, chia cho số thứ nhất, rồi nhân với 100. Với phèn xanh:
$$ \frac{\qty{249.677}{} - \qty{159.602}{}}{\qty{249.677}{}} \times 100 = \qty{36.08}{}. $$

(b) $(246{,}466 - 120{,}361)/246{,}466 = 0{,}5117$, và $(322{,}186 - 142{,}036)/322{,}186 = 0{,}5591$. Hơn một nửa những tinh thể này là nước, vậy mà trông chúng vẫn khô.

(c) Một mol đã mất $0{,}289 \times 249{,}677 = \qty{72.2}{g}$, và $72{,}2/18{,}015 = 4{,}0$. Bốn phân tử nước đã rời đi, và một phân tử ở lại: $\ce{CuSO4.H2O}$, với 177,617 g/mol.
:::

::: hint exr:hlo-not-whole
Hãy nghĩ đến một dòng chữ có chữ số ở cả hai bên dấu chấm câu.
:::

::: answer exr:hlo-not-whole
(a) Nó từ chối ở vị trí 3: một số bắt đầu bằng 0. Chúng ta đã quyết định như vậy, và đó không phải là lỗi. (b) Bây giờ là `int`, khi ấy là `float64`. (c) 68,493 g/mol. (d) Chẳng hạn `CuSO4.5H2O`.
:::

::: solution exr:hlo-not-whole
(a) Chương trình được làm cho các số đếm nguyên. Nó nói ra điều đó, và như thế tốt hơn là đọc sai. Chỉ khi có ai hứa với bạn nhiều hơn thì đó mới là lỗi.

(b) Các số đếm nằm trong những hộp kiểu `int`. Bạn cần `float64` cho chúng, kể cả trong map.

(c) "*Các chữ số sau một kí hiệu hoặc sau dấu đóng ngoặc:* đọc tất cả thành một số. Nếu sau đó có dấu chấm câu và sau dấu chấm là một chữ số, hãy đọc các chữ số ấy thành phần thập phân. Nếu không có chữ số nào thì số ấy là 1." Câu hỏi về số không ở đầu cũng phải đổi: `0.94` được phép, còn `03` thì không. Khối lượng là $0{,}94 \times 55{,}845 + 15{,}999 = 68{,}493$.

(d) `CuSO4.5H2O` có thể là muối với năm phân tử nước, hoặc 4,5 nguyên tử oxygen với một phân tử nước, $\mathrm{CuSO_{4.5}H_2O}$. Cả hai cách đọc đều giữ đúng quy tắc. Vậy bạn phải quyết định. Hoặc dấu chấm câu luôn luôn ngăn phần thập phân, và với muối ngậm nước thì bạn đòi dấu chấm giữa dòng; hoặc các số có phần thập phân cần một dấu riêng. Chúng tôi sẽ chọn cách thứ nhất.
:::

::: hint exr:hlo-parser-backwards
Hãy lấy ra khỏi danh sách những gì đứng đầu, và phần còn lại chỉ là một bước đơn giản. Trong (d), hãy vẽ hai phân tử có những nguyên tử này.
:::

::: answer exr:hlo-parser-backwards
(a) $\ce{C2H4O2}$, $\ce{H8N2O4S}$, $\ce{CaH2O2}$. (c) $\ce{C2H4O2}$. Các nhóm và thứ tự của chúng đã mất. (d) Không.
:::

::: solution exr:hlo-parser-backwards
(a) Danh sách đầu có carbon, nên C và H đứng trước. Hai danh sách kia không có carbon, và tất cả xếp theo bảng chữ cái: H, N, O, S và Ca, H, O.

(b) Có thể nói như sau:

1. Nếu danh sách có C, viết C cùng với số của nó và bỏ nó khỏi danh sách.
2. Nếu bạn đã viết C và danh sách có H, viết H cùng với số của nó và bỏ nó đi.
3. Xếp các kí hiệu còn lại theo thứ tự bảng chữ cái.
4. Viết từng kí hiệu cùng với số của nó.
5. Số 1 thì không viết.

(c) Bộ phân tích cú pháp cho C 2, H 4, O 2, và đường về cho $\ce{C2H4O2}$. Dòng chữ `CH3COOH` nói rằng ba nguyên tử hydrogen gắn vào một carbon và nguyên tử thứ tư gắn vào một oxygen. Danh sách nguyên tử không còn biết điều đó.

(d) Không. Acetic acid (axit axetic) và methyl formate (metyl fomat) có cùng một danh sách, mà mùi và nhiệt độ sôi thì khác nhau. Một bảng xếp theo thứ tự này rất tiện để tìm một công thức, nhưng không nói được đó là chất gì.
:::

::: hint exr:hlo-four-characters
Mỗi vị trí có số lựa chọn riêng, và các số lựa chọn nhân với nhau. Những kiểu loại trừ nhau thì cộng lại.
:::

::: answer exr:hlo-four-characters
(a) 14 776 336. (b) 110 384. (c) 2,1 phần trăm. (d) Khoảng 1 trên 48.
:::

::: solution exr:hlo-four-characters
(a) $62 \times 62 \times 62 \times 62 = 14\,776\,336$.

(b) Bốn kí hiệu một chữ: $14^4 = 38\,416$. Hai kí hiệu hai chữ: $104^2 = 10\,816$. Một kí hiệu hai chữ và hai kí hiệu một chữ: $104 \times 14^2 = 20\,384$, và kí hiệu dài có thể đứng đầu, đứng giữa hoặc đứng cuối, nên có $3 \times 20\,384 = 61\,152$. Tất cả là 110 384.

(c) $310\,004/14\,776\,336 = 0{,}021$.

(d) Con mèo có một phần 48 cơ hội gõ ra một công thức đúng, nếu nó chạm vào cả 62 kí tự với khả năng như nhau. Vậy chương trình hầu như lúc nào cũng bắt được con mèo. Người đang mệt thì không gõ bừa. Người ấy viết `CaOH2` thay cho `Ca(OH)2` hoặc `CO` thay cho `Co`, và những chỗ lỡ tay ấy nằm sát các công thức đúng khác. Chương trình dễ tìm ra những lỗi kì quặc, còn những lỗi hay gặp thì khó hơn.
:::

::: hint exr:hlo-kind-to-everybody
Hãy viết ra những gì chương trình có trong tay sau bước đầu tiên. Từ dòng chữ ấy, câu hỏi nào không ai trả lời được nữa?
:::

::: answer exr:hlo-kind-to-everybody
(a) `NaCl` và `KOH` ra đúng, ba chất kia ra sai. (b) 216,877 và 117,866. (c) Nó đọc N, rồi Ac, và mắc kẹt ở L. (d) Chữ hoa hay chữ thường, điều đó đã mất.
:::

::: solution exr:hlo-kind-to-everybody
(a) `NACL`: NA là natri (sodium) và CL là chlorine (clo). `KOH`: KO không phải là nguyên tố, vậy lấy K; rồi OH cũng không phải, vậy lấy O và H. `CO2` thành Co 2, hai nguyên tử cobalt. `CACO3` thành Ca 1, Co 3. `HF` thành hafnium (hafni), một nguyên tử.

(b) $40{,}078 + 3 \times 58{,}933 = 216{,}877$ cho đá phấn, và $2 \times 58{,}933 = 117{,}866$ cho carbon dioxide.

(c) N là một nguyên tố, nên nó lấy nitơ (nitrogen). A thì không, nên nó lấy `AC`, tức là actinium (actini). Khi ấy chỉ còn `L`, mà không có nguyên tố nào như vậy. Thế là muối ăn hoàn toàn không đọc được.

(d) Sau bước đầu tiên, `CO` và `Co` là cùng một dòng chữ. Chỗ khác nhau nằm ở chữ hoa và chữ thường, và anh ấy đã vứt nó đi trước khi đặt câu hỏi đầu tiên. Không thứ tự câu hỏi nào mang nó trở lại. Chỉ cần một thay đổi: bỏ bước đầu tiên và giữ các chữ cái như người ta đã gõ. Với `nacl`, chương trình nên dừng lại và có thể hỏi: "có phải bạn định viết NaCl?" Con người trả lời có hoặc không. Chương trình của chúng ta còn thận trọng hơn. Nó nêu vị trí và không đoán gì ở đây, vì mỗi lần nó chỉ thử đổi một chữ cái.
:::
