---
title: Một đám mây
source: content/Q2-computational-chemistry/11-charges-orbitals-and-stories/01-one-cloud.md
source_hash: "81a72c9c"
translator: agent:vi-2026-12
reviewed_by: ""
---

Một lần chạy đã xong. Ở cuối tệp có một năng lượng, một moment lưỡng cực, một danh sách các mức, một danh sách các điện tích và nhiều thứ nữa. Tất cả đều có bốn chữ số sau dấu phẩy, và trông đều giống nhau. Một người trong phòng thí nghiệm đo được những thứ nào trong số đó?

## Chương trình tính ra cái gì {#sec:chg-what-is-computed}

Hartree-Fock và B3LYP đều kết thúc bằng một bảng $\mathsf P$ và cùng với nó là một mật độ: ở mỗi chỗ trong không gian, nó cho biết có bao nhiêu electron trên một đơn vị thể tích. Hãy quay lại tấm bản đồ bên phải của @fig:chg-three-views. Nó cho thấy mật độ của nước trong mặt phẳng của các nguyên tử. Các đường chen chúc quanh hạt nhân oxygen, vì ở đó đám mây có một đỉnh nhọn. Về phía các nguyên tử hydrogen, chúng chỉ phình ra. Ra xa hơn nữa, mỗi đường đi vòng quanh cả ba nguyên tử. Hãy tìm chỗ mà oxygen hết và hydrogen bắt đầu. Bạn thấy một sườn dốc, chứ không thấy hàng rào.

Đám mây này không phải là một câu chuyện. Tia X bị các electron làm tán xạ, nên một tinh thể trả lời bằng một hoạ tiết phụ thuộc vào mật độ, và từ hoạ tiết ấy người ta dựng ra những tấm bản đồ của mật độ. Tấm bản đồ của chúng ta được tính bằng một phương pháp và một bộ hàm, và nó có sai số. Nhưng trong tự nhiên có một thứ để bạn đem ra so với nó.

Bây giờ hãy đi theo đường thẳng từ oxygen đến một trong hai nguyên tử hydrogen, như ở @fig:chg-bond. Từ hạt nhân oxygen, mật độ đổ dốc xuống. Rồi nó nằm gần như phẳng trong vài chục picomet, và phía sau hạt nhân hydrogen nó lại đi xuống. Dọc theo đó chẳng có gì nói "ranh giới ở đây". Phần phẳng có một chỗ thấp nhất, và có những quy tắc cho một mặt đi qua những chỗ như thế. Đó là một lựa chọn, và những lựa chọn khác cũng tốt như vậy.

::: figure fig:chg-bond {fig=q2-11-where-is-the-atom width=1}
Mật độ của nước dọc theo đường thẳng qua oxygen và một nguyên tử hydrogen, bằng Hartree-Fock/STO-3G. Thang đi theo các luỹ thừa của mười. Các dấu là hai hạt nhân và chỗ thấp nhất ở giữa chúng.
:::

Chỗ thấp nhất cách oxygen 73 pm, với mật độ 0,370 đơn vị nguyên tử. Cái gò phía sau nó chỉ lên đến 0,381. Vậy một ranh giới ở chỗ này dựa vào một hiệu số bằng 0,01. Và bộ hàm thì nhỏ. Đám mây thật cũng có một đỉnh nhỏ ở mỗi hạt nhân hydrogen, và các hàm tròn trĩnh của STO-3G quá trơn nên không cho thấy nó.

::: remark rem:chg-to-come (Những con số còn chưa đến)
Chúng tôi đã dự định 29 lần chạy cho chương này, và ba lần trong số đó có kết quả ở đây. Hai lần là nước với B3LYP trong các bộ STO-3G và 6-31G*. Lần thứ ba cho các orbital của nước bằng Hartree-Fock/STO-3G, và cũng từ đó mà chúng tôi vẽ các bản đồ của đám mây. Còn chưa đến là nước trong hai bộ lớn hơn, bảy phân tử nữa, trong đó có methanol và formaldehyde, và các bản đồ của đám mây trong một bộ lớn. Cho đến lúc ấy, bạn không thấy con số nào của chúng tôi cho những việc này. Chúng tôi để trống các chỗ ấy và không điền gì vào.
:::

## Hai cực của một đám mây {#sec:chg-poles}

Từ mật độ, bạn có thể tính những con số không cần ranh giới. Con số đầu tiên là số electron. Con số tiếp theo là moment lưỡng cực. Tập P1 dựng nó từ hai điện tích và một khoảng cách. Ở đây có các điện tích điểm, tức là các hạt nhân, và một đám mây. Vậy mỗi hạt nhân cộng vào điện tích của nó nhân với chỗ của nó, và mỗi mẩu của đám mây lấy đi điện tích của nó nhân với chỗ của nó.

::: law law:chg-dipole (Moment lưỡng cực của một phân tử) {evidence=lab:chg-dipole-by-three lean="none: một định nghĩa của vật lí, một tổng trên các hạt nhân và một tích phân trên đám mây"}
Một phân tử có các hạt nhân mang điện tích $Z_\mathrm A$ ở các chỗ $\mathbf R_\mathrm A$, và các electron với mật độ $\rho$. Trong đơn vị nguyên tử, moment lưỡng cực của nó là
$$ \boldsymbol\mu = \sum_\mathrm A Z_\mathrm A\,\mathbf R_\mathrm A - \int\rho\,\mathbf r\,\mathrm dV. $$ {#eq:chg-dipole}
Nếu cả phân tử không mang điện, gốc toạ độ đặt ở đâu cũng được.
:::

Một đơn vị nguyên tử của moment lưỡng cực là 2,5417 D. Công thức có mặt mọi electron và không có nguyên tử nào, trừ các hạt nhân, vốn là những điểm. Và kết quả đo được: một chất khí trong điện trường cho thấy nó, và các vạch của những phân tử quay cũng vậy.

::: example ex:chg-measured-dipoles (Đám mây của chúng ta có tốt không?)
*Hãy tính moment lưỡng cực của nước từ đám mây, và tra giá trị đo được.* B3LYP cho 1,66 D trong bộ STO-3G và 2,09 D trong 6-31G*, cả hai ở cực tiểu của B3LYP/6-31G*. Giá trị đo được là 1,86 D [@cccbdbdipoles2022].

*Sai số.* Tính được trừ đo được: −0,19 và +0,23 D.

*Điều này cho biết gì?* Đám mây nghiêng về đúng phía, còn độ lớn thì sai từ 10 đến 13 %. Vậy hai bộ này quá nhỏ để cho một moment lưỡng cực tốt, và bạn biết điều đó, vì có một giá trị đo được. Phép thử không nói rằng đám mây đúng ở mọi chỗ. Một chỗ sai gần một hạt nhân, như nhau về mọi phía, hoàn toàn không làm moment lưỡng cực thay đổi.
:::

## Hai cái hộp {#sec:chg-two-boxes}

Bây giờ bạn có thể phân loại. @fig:chg-boxes có hai cái hộp. Hộp bên trái giữ những con số mà tự nhiên cũng có. Bạn được phép trừ một giá trị đo được khỏi chúng và gọi hiệu số là sai số. Hộp bên phải giữ những con số cần một quy tắc do con người đặt ra. Quy tắc khác thì cho con số khác, và không thiết bị nào nói được con số nào đúng.

::: figure fig:chg-boxes {fig=q2-11-two-boxes width=1}
Hai cái hộp cho các kết quả của một chương trình. Trái: một phép đo có thể phán xét chúng. Phải: phải nêu tên một quy tắc, và chỉ công dụng mới phán xét được quy tắc ấy.
:::

Hộp bên phải không phải là một thùng rác. Hãy lấy giá của một căn hộ tính cho mỗi mét vuông. Đã có người phải quyết định xem ban công có được tính hay không, và ở một thành phố khác người ta quyết định khác. Con số ấy vẫn có ích, chừng nào bạn còn biết ai đã đếm và đếm thế nào. Rắc rối bắt đầu khi tên của quy tắc bị đánh mất.

Đây là một trường hợp mà nhiều người xếp sai. Có những bài báo in một tấm bản đồ cho thấy chỗ nào phân tử có mật độ cao hơn các nguyên tử tự do của nó đặt ở đúng những chỗ ấy, và chỗ nào thấp hơn. Trông nó như một bức ảnh chụp các liên kết. Nhưng "nguyên tử tự do ở đúng chỗ ấy" là gì? Một nguyên tử oxygen tự do có đám mây không tròn, và nó có thể đứng theo nhiều kiểu. Phải có người chọn một kiểu, hoặc lấy trung bình của tất cả. Vậy tấm bản đồ có một lựa chọn ở bên trong, và nó thuộc về hộp bên phải.

::: check chk:chg-sort-ten
@fig:chg-check-sort có mười kết quả của một chương trình. Một phép đo phán xét được những kết quả nào? Với mỗi kết quả còn lại, hãy nói phải nêu tên thứ gì bên cạnh con số. (Phân tử này là methanol, một chất độc có thể làm mù mắt và gây chết người [@pubchemmethanol2026]. Ở đây nó chỉ nằm trên giấy.)
:::

::: figure fig:chg-check-sort {fig=q2-11-check-sort-ten width=1}
Mười kết quả cho một phân tử methanol. Hãy phân loại chúng.
:::
