---
title: Có tin được không?
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/05-can-you-trust-it.md
source_hash: a1dff7ec
translator: agent:vi-2026-12
reviewed_by: ""
---

@fig:num-program-says, bên trái, là một đường cong do chương trình đưa ra. Đó là chất B của chuỗi ở @sec:num-chain. Đường cong trơn tru. Nó bắt đầu từ không, đi lên, có một đỉnh rồi đi xuống, đúng như phải thế. Không có gì âm và không có gì nổ tung. Bạn có đem in nó không?

::: figure fig:num-program-says {fig=f1-13-program-says width=1}
Trái: phần của B, tính bằng những bước lùi 4 phút và vẽ thành một đường trơn. Phải: cũng đường cong ấy, một lần tính với nửa bước, và công thức.
:::

Nó sai một phần năm. Đỉnh đáng lẽ là 0,296 mà lại là 0,241, và đến chậm hai phút. Bạn thấy điều đó ở bên phải, nơi công thức đứng cạnh nó. Không có công thức thì trong hình chẳng có gì cảnh báo bạn. Đường ấy trơn đến thế vì chương trình vẽ đã vẽ nó trơn.

Một con số tính ra có thể sai vì ba lí do. Bước quá dài, hoặc quy tắc trong chương trình không phải quy tắc bạn định viết, hoặc quy tắc ấy không phải quy tắc của tự nhiên. Trong cả ba trường hợp, con số trông y như nhau. Vậy bạn phải đặt câu hỏi cho nó.

## Bốn phép thử {#sec:num-four-tests}

@fig:num-four-tests có bốn phép thử. Không phép thử nào một mình mà đủ, vì mỗi phép không thấy được một điều mà phép khác thấy.

::: figure fig:num-four-tests {fig=f1-13-four-tests width=1}
Bốn phép thử cho một con số tính ra. Hãy đọc cả cột cuối.
:::

**Tổng.** Phải có cái gì đó giữ nguyên: số nguyên tử, điện tích, khối lượng. Với chuỗi này, đó là A + B + C. Trong @fig:num-total-drifts, có người đã quên một số hạng, phần B đi tiếp sang C. Từng đường cong riêng thì trông đều có thể đúng, nhưng tổng leo từ 1 lên 2,7. Phép thử này chỉ tốn thêm một cột trong bảng, nên hãy luôn để cột ấy ở đó.

::: figure fig:num-total-drifts {fig=f1-13-total-drifts width=1}
Chuỗi phản ứng với những bước 2 phút. Bên phải, phần đi từ B sang C có đến C mà không được lấy ra khỏi B.
:::

Nhưng hãy nhớ chặng đi nổ tung ở @sec:num-still-rules. Nó nói $-11{,}068$ cho R và $+11{,}068$ cho P, mà tổng của nó là 1,000. Tổng chỉ thử việc ghi sổ, ngoài ra không thử gì khác.

**Nửa bước.** Bạn đã biết phép thử này từ @rem:num-two-runs. Nó dùng được cả khi không có sẵn công thức nào. Hãy lấy lại chuỗi ấy, nhưng bây giờ B chỉ đi tiếp được khi *hai* B gặp nhau. Khi đó tốc độ tỉ lệ với bình phương của B, và mẹo ở @sec:two-steps-in-a-row không dùng được nữa. Các bước thì chẳng bận tâm.

::: example ex:num-half-the-step (Một chuỗi mà bạn không có công thức)
A biến thành B với 0,10 mỗi phút. Hai B gặp nhau và thành C, và B mất $0{,}50\,\mathrm{B}^2$ mỗi phút, khi B tính bằng phần. Sau 20 phút, bao nhiêu đã thành C? Đây là năm lần tính bằng phương pháp Euler, và mỗi lần khác lần trước bao nhiêu.

| Bước | 4 min | 2 min | 1 min | 30 s | 15 s |
| --- | --- | --- | --- | --- | --- |
| Phần của C | 0,7484 | 0,6993 | 0,6771 | 0,6667 | 0,6617 |
| Thay đổi | | $-0{,}0491$ | $-0{,}0222$ | $-0{,}0104$ | $-0{,}0050$ |

Mỗi thay đổi vào khoảng một nửa thay đổi trước. Vậy các thay đổi còn phải đến là 0,0025; 0,0012; 0,0006 và cứ thế, cộng lại là 0,0050. Đáp số là $0{,}6617 - 0{,}0050 = 0{,}6567$. Một lần tính 4000 bước theo Heun cũng cho 0,6567.
:::

@fig:num-half-the-step cho thấy các lần tính tiến lại gần nhau. Hãy nhìn xem chúng tiến lại thế nào. Các thay đổi nhỏ đi *theo đúng thừa số của phương pháp*: 2 với Euler, 4 với Heun. Nếu của bạn không như thế thì chương trình có lỗi, cả khi các thay đổi nhỏ. Ở đầu bên kia cũng có một giới hạn. Với hàng triệu bước, các lần làm tròn của máy tính cộng dồn lại, và khi ấy bước ngắn hơn lại làm mọi thứ tệ hơn. Chương 12 nói thêm về điều này.

::: figure fig:num-half-the-step {fig=f1-13-half-the-step width=1}
Chuỗi mà trong đó hai B phải gặp nhau. Trái: các lần tính tiến lại gần nhau khi bước ngắn đi. Phải: giá trị cuối của mỗi lần tính, đặt trên độ dài bước của nó.
:::

**Một trường hợp đã biết.** Hãy tắt bớt thứ gì đó cho đến khi có một công thức áp dụng được. Bắt đầu chuỗi của ví dụ với chỉ mình B. Khi đó B phải theo $1/(1 + 0{,}50\,t)$, theo công thức ở @sec:fas-second-order, và sau 20 phút phải còn 0,0909. Chương trình với bước 15 s nói 0,0884, và với nửa bước thì nó đến gần hơn. Thế là tốt. Bây giờ giả sử có người gõ $0{,}50\,\mathrm{B}$ thay vì $0{,}50\,\mathrm{B}^2$. Tổng vẫn là 1. Nửa bước cho một dãy số êm ả và đứng yên ở 0,831. Chỉ có trường hợp đã biết kêu lên: còn lại 0,000 02 chứ không phải 0,09.

**Một cách thứ hai.** Hãy làm bằng một phương pháp khác, với một chương trình khác, hoặc để một người khác làm, người chưa xem bài của bạn. Với pH của nước chanh, ta đã chia đôi và còn có thể dùng tiếp tuyến. Nếu cả hai cho 5,03 thì khó mà có lỗi trong việc tìm nghiệm. Cách thứ hai tốn công nhất và là phép thử tốt nhất, vì trong đó không có thói quen của chính bạn.

## Năm bài báo và một dấu trừ {#sec:num-minus-sign}

Từ năm 2001, một phòng thí nghiệm có tiếng công bố hình dạng của vài protein chuyên chở các chất qua thành tế bào. Các hình dạng ấy được tính ra từ ảnh tia X. Trên đường đi có một chương trình nhỏ do chính phòng thí nghiệm viết. Nó đổi chỗ hai cột, và vì thế một hiệu nhỏ bị đổi dấu trong toàn bộ dữ liệu. Năm 2006, nhóm này rút lại năm bài báo [@matthews2007].

Chuyện ấy lộ ra thế nào? Một nhóm khác đã đo một protein cùng họ, và hai hình dạng không khớp nhau [@ward2007]. Đó là phép thử thứ tư, một cách thứ hai, do người khác làm. Rồi nhóm đầu tiên quay lại và tự tìm ra dấu trừ ấy.

Hãy nhìn xem trước đó đã có những gì. Trong các con số có một lời cảnh báo. Một số đo cho biết mô hình lệch dữ liệu đến đâu cao khác thường, và người ta giải thích nó bằng sự mất trật tự trong tinh thể [@matthews2007]. Một cách tính khác làm cho con số ấy trông hợp lí, "vì vậy người ta đã đặt niềm tin vào các mô hình này" [@ward2007]. Đó là những người cẩn thận, và không có gian dối nào. Khi một phép thử lên tiếng, ta rất dễ muốn tìm một lí do để lần này nó không tính.

::: remark rem:num-small-programs (Chương trình nhỏ ở giữa)
Các chương trình lớn có hàng nghìn người dùng, và những người ấy đã tìm ra nhiều lỗi. Mười dòng bạn viết đêm qua để đổi một bảng thành bảng khác thì chỉ có một người dùng. Hãy cho cả chúng một trường hợp đã biết: một bảng ba hàng mà bạn biết đáp số.
:::

## Ta đã quên đặt cái gì lên cân? {#sec:num-potassium}

Bây giờ đến vết bẩn ở @sec:num-the-curve. pH tính được của nước chanh không có baking soda là 1,79, còn các giá trị đo được đi từ 2,0 đến 2,6 [@fda2007]. Bốn phép thử có giúp gì không? Các điện tích cộng lại vừa khớp. Chia nhỏ khoảng thêm nữa chẳng đổi gì. Một acid có một proton cho ra đúng như trong @ex:num-acetic. Các tiếp tuyến tìm ra cùng một nghiệm. Cả bốn đều qua, mà con số vẫn sai.

Vậy phép tính giải đúng phương trình, nhưng phương trình không phải là quả chanh. Ta đã đặt citric acid và nước lên cân, ngoài ra không có gì. Nhưng quả chanh là một phần của cái cây, và nước ép từ cây chứa potassium. Bảng thực phẩm của Hoa Kỳ ghi 103 mg potassium trong 100 g nước chanh vàng tươi [@usdafdc2025]. Nếu coi 100 g là 100 mL, thì đó là
$$ \frac{\qty{0.103}{g}}{\qty{39.1}{g/mol} \times \qty{0.100}{L}} = \qty{0.026}{mol/L} $$
ion $\ce{K+}$. Con số này lớn hơn cả oxonium, chỉ có 0,016 mol/L ở pH 1,79. Nó nằm bên dương của cân bằng điện tích, y như sodium của baking soda, và ta đã bỏ quên nó.

::: example ex:num-potassium (Quả chanh có potassium)
Hãy viết $[\ce{Na+}] + [\ce{K+}]$ vào @eq:num-lemon, với 0,0263 mol/L potassium và không có baking soda. Thử pH 2,14. Ở đó $h = 0{,}00724$. Các trọng số, tất cả nhân với $10^{-9}$, là 380 cho acid còn nguyên và 57,5 cho dạng có một điện tích. Hai số kia là 0,3 và nhỏ hơn nữa, nên hãy bỏ đi. Điện tích trung bình là $57{,}5/437{,}5 = 0{,}131$, và bên âm là $0{,}25 \times 0{,}131 = 0{,}0329$. Bên dương là $0{,}0072 + 0{,}0263 = 0{,}0335$. Chúng lệch nhau hai phần trăm. Dạng có trọng số 0,3 mang hai điện tích, và nếu bạn tính cả nó thì bên âm là 0,0332.

Hãy làm phép thử ấy với pH 1,79 và xem giờ bên nào quá nặng.
:::

@fig:num-what-was-missing cho thấy con số di chuyển ra sao. Thêm calcium và magnesium, mỗi thứ 6 mg, nó đi tiếp đến 2,23 và nằm giữa các giá trị đo được.

::: figure fig:num-what-was-missing {fig=f1-13-what-was-missing width=1}
pH tính được của nước chanh khi đặt lên cân ngày càng nhiều điện tích dương của nó. Các điểm dùng các hằng số của @ex:num-lemon. Các thanh mảnh cho biết ba bộ hằng số khác trong cùng bộ sưu tập sẽ đặt chúng ở đâu. Dữ liệu: [@iupac2026; @usdafdc2025; @fda2007].
:::

Một chương trình tốt hơn cũng không giúp bạn tìm ra điều này. Phải có người hỏi trong quả chanh có những gì.

## Bao nhiêu chữ số? {#sec:num-how-many-digits}

Các thanh mảnh trong hình còn cho bạn biết một điều khác. Các hằng số của citric acid đã được đo nhiều lần, trong nước có những lượng muối khác nhau. Với nước chanh có hai mol baking soda, ba bộ hằng số khác trong cùng bộ sưu tập cho 4,73; 5,02 và 5,79 [@iupac2026]. Ta đã tìm được 5,03. Bộ cho 5,79 được chính bộ sưu tập đánh dấu là không chắc chắn.

Vậy pH là bao nhiêu? Cách chia đôi có thể cho bạn mười chữ số: 5,033 686 221. Tự nhiên không hứa những chữ số ấy. pH bằng 5, có lẽ hơn kém vài phần mười, đó là điều ta biết. Phép tính là phần chính xác nhất trong cả câu chuyện, bỏ xa các phần khác, và chính vì thế nó không được quyền quyết định số chữ số.

Đưa một con số như vậy cho người khác thì phải làm sao? Hãy viết bên cạnh nó những gì người khác cần để nghi ngờ nó. Với cái cốc của ta, có thể viết thế này:

> Nước chanh có hai mol baking soda ứng với mỗi mol citric acid: pH khoảng 5,0.
> Cân bằng điện tích, giải bằng cách chia đôi đến 0,001; tiếp tuyến cho cùng kết quả.
> Acid 0,25 mol/L; hằng số ở 20 °C trong muối 0,1 mol/L; các hằng số khác cho 4,7 đến 5,8.
> Đã bỏ qua: potassium (tăng thêm khoảng 0,15), $\ce{CO2}$ còn tan trong nước (làm thấp đi).

Một con số có những dòng này thì kiểm tra, làm lại và cải thiện được. Một con số không có chúng thì chỉ có thể tin hoặc không.

::: check chk:can-you-trust-it
1. Phép thử nào trong bốn phép tìm ra mỗi lỗi sau? (a) Bước dài gấp ba lần mức nên dùng. (b) Phần rời A được cộng vào B hai lần. (c) Hằng số tốc độ 0,15 mỗi phút bị gõ thành 0,51.
2. Ba lần tính theo Euler cho 2,480; 2,440 và 2,420, mỗi lần với nửa bước của lần trước. Đáp số tốt nhất của bạn là gì? Bạn sẽ nói gì nếu chúng cho 2,480; 2,440 và 2,401?
3. Một chương trình đi theo phản ứng A + B → C. Hãy nêu hai tổng phải giữ nguyên.
4. Bạn muốn thử một chương trình tính pH của một acid có ba proton. Làm sao biến nó thành bài toán mà bạn biết đáp số?
5. Một người bạn nói: "Mình đi những bước một phần triệu giây, nên kết quả là chính xác." Hãy nêu hai điều vẫn có thể sai.
:::

Giờ bạn có một đường cong cho quả chanh, và biết nó bỏ qua những gì. Phần còn lại không tính ra được. Phải có sáu cái cốc, một quả chanh và một mẩu giấy biết đổi màu.
