---
title: Điều gì xảy ra khi bộ hàm lớn lên
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/03-what-happens-when-the-set-grows.md
source_hash: "e626b533"
translator: agent:vi-2026-12
reviewed_by: ""
---

Chương 3 đã dạy bạn một thói quen tốt: khi nghi ngờ một con số, hãy lấy một bộ lớn hơn và xem nó có dời đi không. Với năng lượng thì cách này dùng được. Các con số đi xuống một cái thang, và các bước nhỏ dần. Hãy bắt đầu y như vậy với điện tích của nguyên tử oxygen trong nước.

## Hai bộ hàm, năm đường {#sec:chg-two-sets}

@fig:chg-set có hai bộ, STO-3G với 7 hàm và 6-31G* với 18 hàm. Hình dạng của phân tử là như nhau ở cả hai lần chạy.

::: figure fig:chg-set {fig=q2-11-charges-against-the-set width=1}
Điện tích của nguyên tử oxygen trong nước theo năm quy tắc và hai bộ hàm, cả hai với B3LYP ở cực tiểu của B3LYP/6-31G*. Hai điểm mới là bước đầu. Chúng không cho biết một đường có giới hạn hay không.
:::

Cả năm đường đều đi xuống, nhưng không song song. Hai quy tắc đếm mọi hàm của bộ, của Mulliken và của Löwdin, xuống nhiều nhất. Quy tắc của Hirshfeld, chỉ nhìn đám mây, xuống ít nhất. Các đường thậm chí còn cắt nhau: trong bộ nhỏ, phép khớp với trường cho nguyên tử oxygen âm nhất, còn trong bộ lớn hơn thì là quy tắc của Mulliken.

::: example ex:chg-five-rules (Một nguyên tử trong mười con số)
*Nước, điện tích của oxygen tính theo đơn vị $e$, B3LYP.*

| Quy tắc | STO-3G | 6-31G* | thay đổi |
| ------------ | ---: | ---: | ---: |
| Mulliken | −0,36 | −0,79 | −0,44 |
| Löwdin | −0,25 | −0,62 | −0,37 |
| nội tại | −0,46 | −0,68 | −0,21 |
| Hirshfeld | −0,23 | −0,34 | −0,12 |
| trường | −0,58 | −0,75 | −0,17 |

*Đọc theo cột.* Với một đám mây, các câu trả lời cách nhau 0,36 trong STO-3G và 0,45 trong 6-31G*. Đây là phần do quy tắc gây ra.

*Đọc theo hàng.* Với một quy tắc, câu trả lời dời đi từ 0,12 đến 0,44. Đây là phần do bộ hàm gây ra. Các thay đổi được tính trước khi làm tròn.
:::

Vậy lời dự đoán lúc đầu có một câu trả lời đầu tiên. Từ 7 lên 18 hàm, năm quy tắc không lại gần nhau hơn. Một bộ lớn hơn làm cho *đám mây* tốt hơn. Nó không làm cho *các quy tắc* đồng ý với nhau, vì chúng trả lời những câu hỏi khác nhau.

::: remark rem:chg-sets-to-come (Những con số còn chưa đến)
Các lần chạy của chúng tôi cho nước trong hai bộ lớn hơn def2-TZVP và aug-cc-pVTZ còn chưa xong, và các lần chạy cho methanol và formaldehyde cũng vậy. Khi chúng xong, mục này sẽ cho thấy đường nào trong năm đường trở nên phẳng. Cho đến lúc ấy, bạn không thấy con số nào của chúng tôi cho những việc này. Chúng tôi để trống các chỗ ấy và không điền gì vào. Với hai trong năm quy tắc, những người khác đã có các con số như thế, và mục sau dùng chúng.
:::

Bạn có thể nghĩ trước. Bộ aug-cc-pVTZ thêm các hàm rộng cho mỗi nguyên tử. Tâm của chúng ở các hạt nhân, nhưng phần lớn thể tích của chúng nằm trên các hàng xóm. Bây giờ có nhiều cách để viết ra gần như *cùng một đám mây*, có cách dùng nhiều hàm của hydrogen hơn và có cách dùng nhiều hàm của oxygen hơn. Chương trình lấy cách có năng lượng thấp nhất, chỉ hơn nhau một sợi tóc. Một quy tắc đếm hàm thì đọc sợi tóc ấy như thể nó là hoá học. Cuối con đường này là trường hợp ở Mục 2, với tất cả các hàm nằm trên một nguyên tử.

## Đám mây tốt hơn, điện tích khác {#sec:chg-better-clouds}

Sợi tóc ấy có lớn bằng hoá học không? Những người khác đã chạy nước trong nhiều bộ, và một bộ sưu tập công khai có các kết quả [@cccbdbcharges2022]. @fig:chg-better-clouds có chín bộ trong số đó. Từ trái sang phải bạn đọc moment lưỡng cực, thứ mà một phép đo có thể phán xét. Từ dưới lên trên bạn đọc điện tích theo lối chia đôi, thứ mà không gì phán xét được.

::: figure fig:chg-better-clouds {fig=q2-11-better-cloud-other-charge width=1}
Nước trong chín bộ hàm với B3LYP: moment lưỡng cực của đám mây và điện tích của oxygen theo quy tắc Mulliken. Hình tam giác: do người khác tính, mỗi điểm ở hình dạng mà chính bộ hàm ấy tìm ra [@cccbdbcharges2022]. Vạch đen là moment lưỡng cực đo được [@cccbdbdipoles2022]. Các nét nối những bộ của cùng một cái thang.
:::

Hãy lần theo ba bộ có "aug" trong tên. Moment lưỡng cực của chúng là 1,854; 1,847 và 1,846 D, và cả ba cách giá trị đo được không quá 0,02 D. Phần này của đám mây đã đứng yên. Điện tích thì chưa. Nó đi −0,17; −0,36; −0,59, và mỗi bước đặt thêm khoảng 0,2 electron lên nguyên tử oxygen. Không có gì trong dãy cho bạn biết nó dừng ở đâu.

Bây giờ hãy nhìn hình tam giác ở trên cùng. Nó thuộc về một bộ tên là Sadlej pVTZ, và bộ này có các hàm rộng cả trên hydrogen [@bsesadlej2019]. Moment lưỡng cực của nó là 1,862 D, tốt như những bộ kia. Vậy mà quy tắc chia đôi cho nguyên tử oxygen một điện tích *dương* 0,62. Nếu chỉ nhìn con số này, oxygen là nguyên tử cho electron đi.

Ở đây không ai nhầm cả, và chương trình đã làm đúng điều được bảo. Lí do có lẽ là sợi tóc nói ở trên. Các hàm rộng có tâm ở hydrogen mô tả một phần của đám mây gần oxygen, và quy tắc ghi phần này vào sổ của hydrogen. Chúng tôi chưa thử điều này cho bộ ở trên cùng.

Một quy tắc nhìn đám mây từ bên ngoài thì điềm tĩnh hơn. Cũng bộ sưu tập ấy có điện tích từ trường trong bốn bộ: 6-31G\*, 6-31+G\*\*, 6-311G\* và cc-pVTZ. Theo lối chia đôi, nguyên tử oxygen dời đi 0,36 giữa bốn bộ này, từ −0,80 đến −0,44. Theo trường, nó dời đi 0,13, từ −0,83 đến −0,70.

Hai điều cần lưu ý. Bộ sưu tập để mỗi bộ hàm tự tìm hình dạng của mình, còn các lần chạy của chúng tôi giữ nguyên một hình dạng. Vì thế hai bên không khớp nhau ở chữ số thứ hai: trong STO-3G, oxygen có −0,30 ở đó và −0,36 trong lần chạy của chúng tôi. Và đây là một phân tử. Ở một phân tử khác điện tích chạy đi xa đến đâu, bạn chỉ thấy được khi thử.

## Moment lưỡng cực có một người phán xét {#sec:chg-dipole-judge}

Moment lưỡng cực của hai đám mây ấy cũng dời đi, từ 1,66 lên 2,09 D. Vậy một phần của những gì các điện tích đã làm không phải là trò của cách đếm. Trong bộ lớn hơn, đám mây nghiêng thêm về phía oxygen.

Nhưng với moment lưỡng cực, bạn biết con đường phải kết thúc ở đâu. Giá trị đo được là 1,86 D [@cccbdbdipoles2022]. Bộ nhỏ đứng thấp hơn nó 0,19 D, và bộ lớn hơn đứng cao hơn nó 0,23 D. Với mỗi lần chạy, bạn nói được nó sai bao nhiêu. Với điện tích của nguyên tử oxygen, bạn có −0,36 và −0,79 theo một quy tắc, và không có thiết bị nào cho biết con số nào trong hai số gần với cái gì hơn. Đó là chỗ khác nhau giữa hai cái hộp của @fig:chg-boxes.

## Một phép thử cho các điện tích {#sec:chg-test}

Điện tích thì không có giá trị đo được. Nhưng các điện tích cũng tạo ra một moment lưỡng cực. Bạn đặt chúng vào chỗ của các hạt nhân rồi cộng lại. Khi đó bạn so được kết quả với moment lưỡng cực của đám mây mà từ đó các điện tích đã được cắt ra. Ở @lab:chg-dipole-by-three bạn làm điều này cho nước. Với quy tắc Hirshfeld và 6-31G*, các điện tích tạo ra 0,99 D, còn đám mây có 2,09 D.

Một quy tắc có tồi không, nếu các điện tích của nó trượt khỏi moment lưỡng cực? Theo phép thử này thì không. Các điện tích đặt ở hạt nhân mới là một phần của câu chuyện. Đám mây quanh một nguyên tử riêng lẻ cũng có thể nghiêng về một phía, như ở các cặp electron riêng của oxygen. Khi đó nguyên tử có một mũi tên nhỏ của riêng nó. Các quy tắc cắt không gian tính được những mũi tên này. Thomas Manz đã làm vậy cho nước [@manz2020]. Với các điện tích của quy tắc Hirshfeld, moment lưỡng cực ra nhỏ hơn 56 %, gần với 53 % trong lần chạy của chúng tôi. Cộng thêm các mũi tên nhỏ của ba nguyên tử, và sai số bằng không, đúng như nó phải thế: khi ấy không có phần nào của đám mây bị bỏ sót.

Vậy hãy chọn theo công dụng. Một trường lực không có mũi tên nào trên các nguyên tử, chỉ có các điện tích. Với nó, các điện tích phải tự làm hết mọi việc, và một quy tắc khớp với điện thế là quy tắc tự nhiên nhất. Một nhà hoá học muốn so hai nguyên tử carbon thì cần một quy tắc điềm tĩnh, và có thể quên moment lưỡng cực đi.

## Hai mươi câu trả lời cho nước {#sec:chg-twenty}

Năm quy tắc của chúng tôi không phải là một bộ sưu tập lạ đời. @fig:chg-twenty có nguyên tử oxygen của một phân tử nước tính được và hai mươi quy tắc. Tất cả đều có giới hạn khi bộ hàm lớn, vậy ở đây không thể đổ lỗi cho bộ hàm.

::: figure fig:chg-twenty {fig=q2-11-twenty-answers-for-water width=1}
Điện tích của nguyên tử oxygen trong nước theo hai mươi quy tắc, cho một phân tử tính bằng PBE0/def2-TZVPP. Hình tam giác: do người khác tính [@manz2020]. Vạch đứng ở điện tích −0,69, điện tích mà ba điểm cần có để cho moment lưỡng cực của đám mây này.
:::

Nhỏ nhất là −0,29 và lớn nhất là −1,21, gấp hơn bốn lần. Phần lớn các quy tắc nằm giữa −0,6 và −0,9. Vậy khi một bài báo nói "nguyên tử oxygen có điện tích −0,7", bạn đã biết được dấu và cỡ độ lớn. Chữ số thứ hai thuộc về quy tắc.
