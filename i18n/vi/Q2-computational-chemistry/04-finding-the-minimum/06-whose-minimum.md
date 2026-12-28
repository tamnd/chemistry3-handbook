---
title: Cực tiểu của ai?
source: content/Q2-computational-chemistry/04-finding-the-minimum/06-whose-minimum.md
source_hash: "fdb36a48"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bây giờ bạn biết đi, biết dừng và biết kiểm tra. Cuối cùng, bạn cầm trong tay một cấu trúc có các số sóng thực. Đó có phải là *cái* cấu trúc của phân tử không? Nó có hai người chủ, và không ai trong hai người là phân tử cả. Một người là người đã chọn chỗ xuất phát, người kia là phương pháp.

## Thung lũng của chỗ xuất phát {#sec:min-valley-of-the-start}

Một chuyến đi xuống dốc không bao giờ cố ý leo lên đồi. Vì vậy nó kết thúc trong một thung lũng gần chỗ xuất phát, và nó không thể biết rằng sau con đèo kế tiếp có một thung lũng thấp hơn.

::: law law:min-near (Điểm kết thúc thuộc về chỗ xuất phát) {lean="none: một quy tắc kinh nghiệm về các chuyến đi, có ngoại lệ nêu trong bài"}
Một chuyến đi xuống dốc kết thúc trong một thung lũng gần chỗ xuất phát của nó. Năng lượng thấp ở điểm kết thúc không nói gì về những thung lũng mà chuyến đi chưa thấy.
:::

::: figure fig:min-five-starts {fig=q2-04-five-starts-three-valleys width=1 interactive=five-starts-three-valleys}
Năm chỗ xuất phát trên mặt thử và các điểm kết thúc của chúng, với chuyến đi biết học. Trên màn hình, bạn chọn chỗ xuất phát và xem nó dẫn đến đâu.
:::

::: example ex:min-basins (Tô màu bản đồ)
*Hãy để chuyến đi biết học bắt đầu ở 2475 chỗ của một lưới điểm phủ trên mặt thử. Bao nhiêu chuyến kết thúc trong thung lũng thấp nhất?*

*Đoán* một tỉ lệ trước khi đọc tiếp.

*Đếm.* 1240 chuyến kết thúc trong thung lũng bên trái, là thung lũng thấp nhất, 777 trong thung lũng giữa, và 458 trong thung lũng bên phải.

*Tính thành tỉ lệ.* Đó là 50, 31 và 19 phần trăm. Nếu bạn ném phi tiêu vào bản đồ, cứ hai lần thì một lần bạn tìm được thung lũng thấp nhất.

*Nhìn các đường ranh giới* (@fig:min-basins). Chúng chạy gần đúng theo các sống núi, nhưng chúng cũng thuộc về chuyến đi. Chỗ (0,50; 0,50) nằm gần một ranh giới. Từ đó, chuyến đi biết học đi đến thung lũng bên phải, còn chuyến đi với thừa số cố định kết thúc trong thung lũng giữa. Một bước đầu dài có thể vượt qua một sống núi. Vì thế một quy tắc khác hay một chương trình khác cho một bản đồ có ranh giới khác. Còn các thung lũng thì như nhau trong mọi bản đồ.
:::

::: figure fig:min-basins {fig=q2-04-basins-as-colours width=1}
2475 chỗ xuất phát, tô màu theo thung lũng nơi chuyến đi biết học kết thúc.
:::

Với ethanol, đây không phải trò chơi. Nhóm $\ce{O-H}$ của nó có thể chĩa ra xa mạch hoặc sang bên, và mỗi hình dạng có thung lũng riêng (@sec:min-names). Một chương trình xuất phát ở một trong hai thung lũng thì ở lại đó và báo về một cực tiểu hoàn hảo. Nó không nói: "À mà còn một thung lũng nữa."

::: misconception mis:min-the-structure (Chương trình đã tìm ra cấu trúc của phân tử)
Nghe có lí, vì chương trình đã in ra một cấu trúc, kèm thông báo rằng mọi thứ đều ổn. Nhưng nó chỉ tìm ra *một* cực tiểu, ở gần chỗ xuất phát mà một người đã gõ vào. Với năm chỗ xuất phát, bạn nhận được ba câu trả lời trên mặt thử (@sec:min-valley-of-the-start). Câu trung thực là: "Đây là cực tiểu của phương pháp này, đi đến từ chỗ xuất phát này." Chúng tôi không tìm thấy nghiên cứu nào đếm xem sinh viên tin vào câu kia thường xuyên đến đâu. Chúng tôi cho rằng ai mới chỉ dùng một chỗ xuất phát cũng sẽ tin như thế.
:::

::: figure fig:min-error-structure {fig=q2-04-error-found-the-structure width=1}
Hai người, một phân tử, hai chỗ xuất phát. Ai cũng có "cái cấu trúc" của phân tử.
:::

Vậy làm sao tìm ra thung lũng thấp nhất? Bằng nhiều chỗ xuất phát, chọn theo một kế hoạch. Đó là cả một nghề riêng, và Chương 7 chỉ nói về nó.

## Cực tiểu của một phương pháp {#sec:min-of-a-method}

Người chủ thứ hai là phương pháp. Mỗi phương pháp có vùng đất riêng. Các ngọn đồi nằm gần đúng ở những chỗ như nhau, còn các chỗ thấp nhất thì lệch đi một chút. Vì vậy không có "cực tiểu của nước". Có cực tiểu của HF/def2-TZVP, có cực tiểu của B3LYP/def2-TZVP, và có một phân tử thật đã được đo.

Chúng cách nhau bao xa? Chúng tôi đã tính tám liên kết bằng cả hai phương pháp. Hãy đoán trước khi nhìn: một liên kết tính ra thì quá dài hay quá ngắn, và lệch một, mười hay một trăm picomét?

| Liên kết trong | Đo được | HF | Sai số | B3LYP | Sai số |
| --- | ---: | ---: | ---: | ---: | ---: |
| $\ce{H2}$ | 74,14 | 73,5 | −0,6 | 74,4 | +0,2 |
| $\ce{N2}$ | 109,77 | 106,6 | −3,2 | 109,1 | −0,7 |
| $\ce{O2}$ | 120,75 | 115,2 | −5,6 | 120,4 | −0,3 |
| $\ce{CO}$ | 112,83 | 110,3 | −2,5 | 112,5 | −0,3 |
| $\ce{HCl}$ | 127,46 | 126,6 | −0,9 | 128,2 | +0,7 |
| $\ce{CO2}$ | 116,2 | 113,5 | −2,7 | 116,0 | −0,2 |
| $\ce{CH4}$ | 108,7 | 108,3 | −0,4 | 108,9 | +0,2 |
| $\ce{H2O}$ | 95,8 | 94,2 | −1,6 | 96,3 | +0,5 |

Mọi con số đều tính bằng pm. Cả hai phương pháp đều dùng với def2-TZVP, và sai số là giá trị tính trừ giá trị đo.

::: figure fig:min-lengths {fig=q2-04-lengths-against-measured width=1}
Độ dài tính được trừ độ dài đo được của tám liên kết, với Hartree-Fock và với phiếm hàm lai B3LYP, cả hai dùng def2-TZVP. Chúng tôi tự tính. Các độ dài đo được lấy từ hai bảng của NIST [@huberherzberg2026; @nistgeometry2022].
:::

Trước hết hãy nhìn độ lớn. Không sai số nào lớn hơn 6 pm. Bản thân các liên kết dài từ 74 đến 127 pm, nên ngay cả phương pháp cũ kĩ ấy cũng trúng một liên kết trong vòng 5 phần trăm. Giờ hãy nhìn dấu. Các sai số của Hartree-Fock đều cùng một dấu, và trung bình của chúng là −2,2 pm. Các sai số của B3LYP đi theo cả hai phía. Trung bình của chúng là 0,0 pm, và độ lớn trung bình là 0,4 pm.

Trung bình 0,0 không có nghĩa là B3LYP đúng. Hãy nhìn xem ai ở phía nào. Bốn liên kết có một nguyên tử hydrogen đều quá dài, trung bình 0,4 pm. Bốn liên kết không có hydrogen đều quá ngắn, trung bình 0,4 pm. Hai nhóm trái dấu che lấp nhau trong một con số. Chương 12 sẽ trở lại chuyện này.

Hartree-Fock làm các liên kết quá *ngắn*, cả tám cái. Tập Q1 đã thấy điều tương tự với một bộ hàm khác (@sec:scf-molecules). Có một lí do (@fig:min-too-short). Khi bạn kéo hai nguyên tử ra xa nhau, một định thức không thể để hai electron rời nhau, mỗi electron về một nguyên tử. Vì vậy năng lượng lên quá dốc ở phía ngoài. Một bức tường quá dốc ở một bên thì đẩy chỗ thấp nhất sang bên kia.

::: figure fig:min-too-short {fig=q2-04-why-too-short width=1}
Phân tử hydrogen theo một định thức và theo đáp án chính xác trong cùng bộ hàm. Mỗi đường cong được vẽ tính từ chỗ thấp nhất của chính nó. Đường cong của một định thức lên nhanh hơn ở bên phải, và chỗ thấp nhất của nó nằm xa hơn về bên trái.
:::

::: example ex:min-ninth-bond (Dùng sai số trung bình)
Ammonia, $\ce{NH3}$, không có trong bảng. Hartree-Fock với def2-TZVP cho liên kết N-H của nó là 99,9 pm. Bạn chờ đợi gì ở phân tử thật?

*Bước 1, cả tám liên kết.* Sai số trung bình là −2,2 pm, nên bạn trừ nó đi: $99{,}9 + 2{,}2 = \qty{102.1}{pm}$.

*Bước 2, chỉ các liên kết cùng loại.* Bốn liên kết có một nguyên tử hydrogen có các sai số −0,6, −0,9, −0,4 và −1,6. Trung bình của chúng là −0,9 pm, và như thế được $99{,}9 + 0{,}9 = \qty{100.8}{pm}$.

*Giờ hãy nhìn.* Độ dài đo được là 101,2 pm [@nistgeometry2022]. Không hiệu chỉnh thì lệch 1,3 pm. Với trung bình của tất cả thì lệch 0,9 pm, và với trung bình của cùng loại thì lệch 0,4 pm. Một sai số luôn cùng một dấu thì có thể trừ đi một phần, và các phân tử càng giống nhau thì việc ấy càng tốt.

*Cũng vậy với B3LYP.* Lần chạy cho 101,4 pm, quá dài 0,2 pm. Bốn liên kết có hydrogen trung bình quá dài 0,4 pm, nên hiệu chỉnh thì được 101,0 pm. Như thế chẳng tốt hơn trước. Khi một sai số chỉ nhỏ bằng độ tản mát của chính nó thì sai số trung bình chẳng giúp được gì.
:::

## Độ dài nào đã được đo? {#sec:min-measured-length}

Còn lại một cái bẫy, và nó nằm ở phía bên kia, trong phép đo. Bạn so một độ dài tính được với "cái" độ dài đo được của một liên kết. Nhưng các hạt nhân của phân tử thật không bao giờ đứng yên. Ngay ở 0 K chúng vẫn đung đưa.

::: figure fig:min-length-name {fig=q2-04-measured-length-has-a-name width=1}
Đường cong năng lượng của một liên kết với dao động thấp nhất của nó. Chỗ thấp nhất và trung bình qua cả cú đung đưa là hai độ dài khác nhau.
:::

Phía ngoài của thung lũng mềm hơn phía trong. Vì vậy các hạt nhân ở phía ngoài lâu hơn một chút, và độ dài trung bình lớn hơn độ dài ở chỗ thấp nhất. Với carbon monoxide, chỗ thấp nhất là 112,83 pm, còn độ dài suy ra từ trạng thái dao động thấp nhất là 113,09 pm (@sec:rgd-which-length). Một lần tối ưu hoá cho chỗ thấp nhất, nên hãy so nó với con số thứ nhất, mà các bảng gọi là $R_\mathrm{e}$.

Ở đây hai số chênh nhau 0,3 pm, và với các liên kết với hydrogen thì chênh đến 1 hay 2 pm. Đứng cạnh sai số 2,2 pm của Hartree-Fock, bạn có thể quên nó đi. Đứng cạnh một phương pháp đúng đến 0,5 pm thì không được.

::: check chk:min-whose
1. Hai người bạn tối ưu hoá butane bằng cùng một phương pháp. Một người nhận được năng lượng cao hơn 3 kJ/mol. Cả hai đều có danh sách không có dấu trừ. Ai đã làm sai?
2. Câu "Liên kết $\ce{C-C}$ tính được dài 152,7 pm" còn thiếu gì?
3. Vì sao độ dài tính được từ một lần tối ưu hoá *ngắn hơn* trung bình qua cú đung đưa, ngay cả khi phương pháp hoàn hảo?
4. Hãy nhìn @fig:min-basins. Nêu một chỗ xuất phát gần ranh giới, và nói bạn sẽ làm gì trước khi tin vào điểm kết thúc của nó.
:::
