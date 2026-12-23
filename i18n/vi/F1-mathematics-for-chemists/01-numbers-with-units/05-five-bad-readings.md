---
title: Năm cách đọc sai
source: content/F1-mathematics-for-chemists/01-numbers-with-units/05-five-bad-readings.md
source_hash: 8b073257
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một nghiên cứu ở một trường đại học Mỹ, 198 sinh viên môn giải tích tính diện tích và thể tích trên giấy [@dorko2015]. Các con số đều dễ. Vậy mà 73 phần trăm sinh viên ghi sai đơn vị ít nhất một lần, và hay gặp nhất là ghi đơn vị độ dài cho diện tích hoặc thể tích. Thế thì đơn vị không phải là phần dễ của bài toán. Dưới đây là năm cách đọc sai. Các ô này do chúng tôi viết, không lấy từ nghiên cứu ấy. Hãy trả lời câu hỏi trong mỗi ô trước khi đọc tiếp.

::: misconception mis:uni-cubic (Một xentimét khối không phải là một phần trăm mét khối)
Một xentimét là một phần trăm mét. Vậy một xentimét khối là một phần mấy của mét khối?

Là một phần triệu. Xếp những khối vuông 1 cm dọc theo một cạnh của khối lớn, ta được 100 khối. Mặt đáy chứa 100 hàng như thế, và cả hộp chứa 100 lớp như thế (@fig:uni-million-cubes). Trong đơn vị cm³, số mũ thuộc về cả "cm": $\mathrm{cm^3} = (10^{-2}\,\mathrm{m})^3 = 10^{-6}\,\mathrm{m^3}$. Đó chính là quy tắc ở @sec:uni-prefix-power. Vậy nước, với 1 g/cm³, có $10^{-3}\,\mathrm{kg}/10^{-6}\,\mathrm{m^3} = 1000$ kg/m³, tức là một tấn trong mỗi mét khối. Nếu lấy một phần trăm, ta được 0,1 kg/m³, nhẹ hơn cả không khí.
:::

::: figure fig:uni-million-cubes {fig=f1-01-million-cubes width=1}
Một hàng, một lớp và cả hộp. Mỗi bước nhiều gấp một trăm lần bước trước. Các vạch trên cạnh cách nhau 10 cm, vì một xentimét khối riêng lẻ thì quá nhỏ, vẽ ra sẽ không thấy.
:::

::: misconception mis:uni-slash (Một gạch chéo không bao trùm mọi thứ đứng sau nó)
Có người viết hằng số khí là "8,314 J/mol K". Kelvin nằm ở tử số hay mẫu số?

Người ấy muốn nói mẫu số. Nhưng máy tính bỏ túi, và nhiều chương trình, đi từ trái sang phải: chia cho mol, rồi *nhân* với kelvin. Với con số cũng thế. Bạn muốn biết lượng khí trong một mét khối ở 1 bar và 25 °C, $n/V = p/(RT)$, và bạn bấm 100000 / 8,314 × 298,15. Màn hình hiện 3,6 triệu. Kết quả đúng là 40,3 mol, và @fig:uni-two-slashes cho thấy máy đã làm gì thay vào đó. Nếu khí ấy là không khí, mỗi mét khối sẽ nặng khoảng một trăm tấn. Hãy viết J/(mol K) hoặc J mol⁻¹ K⁻¹. Quy tắc của SI rất ngắn: trong một biểu thức, không được có gạch chéo thứ hai nếu thiếu dấu ngoặc [@sibrochure2019]. Kelvin xuống mẫu số bằng cách nào thì bạn đã thấy ở @sec:factors-equal-to-one.
:::

::: figure fig:uni-two-slashes {fig=f1-01-two-slashes width=1}
Cùng những phím ấy, có ngoặc và không có ngoặc. Ở (a), nhiệt độ nằm ở tử số, và kết quả lớn gấp $298{,}15^2$ lần, tức là gần 90 000 lần.
:::

::: misconception mis:uni-right-units (Đơn vị đúng chưa chắc công thức đã đúng)
Phân tử nitơ bay nhanh đến mức nào ở 25 °C? Đơn vị của $R$, $T$ và $M$ chỉ cho một tốc độ, $\sqrt{RT/M}$. Nó bằng 297 m/s. Đó có phải là câu trả lời không?

Độ lớn thì đúng, và đơn vị chỉ làm được đến thế. Tốc độ trung bình lớn gấp $\sqrt{8/\pi}$ lần, tức là 475 m/s. Căn bậc hai của trung bình các bình phương lớn gấp $\sqrt3$ lần, tức là 515 m/s. Tốc độ hay gặp nhất lớn gấp $\sqrt2$ lần, tức là 421 m/s. Tất cả đều tính bằng m/s, và chúng trả lời ba câu hỏi khác nhau (@fig:uni-four-speeds). Những con số đứng trước phải do một phép suy ra mà có, như ở @sec:what-temperature-counts, chứ không bao giờ do đơn vị (@sec:uni-cannot-see).
:::

::: figure fig:uni-four-speeds {fig=f1-01-four-speeds width=1}
Tốc độ của các phân tử nitơ ở 25 °C. Phần diện tích trên một khoảng tốc độ là tỉ lệ phân tử có tốc độ trong khoảng ấy. Ba dấu trên đường cong có cùng đơn vị và cùng $RT/M$ ở bên trong.
:::

::: misconception mis:uni-rise-in-kelvin (Tăng 10 °C không phải là tăng 283 K)
Một cốc có 250 g nước ấm lên 10 °C. Một học sinh đã học thuộc "lúc nào cũng thay bằng kelvin". Thế là em cộng 273,15 và tính $q = 250 \times 4{,}18 \times 283{,}15$ J. Em được bao nhiêu, và sai ở đâu?

Em được 296 kJ. Bây giờ hãy nhìn @fig:uni-ten-degrees. Đưa cốc nước này từ 20 °C lên đến lúc sôi chỉ tốn 84 kJ. Vậy mười độ của em cần nhiệt nhiều gấp ba lần rưỡi. Con số đúng là $250 \times 4{,}18 \times 10$ J = 10,5 kJ. Số 273,15 dùng để dời số 0 của thang, mà trong một độ chênh thì không có số 0. Độ tăng là 10 °C, và cũng là 10 K (@sec:uni-temperature-or-difference).
:::

::: figure fig:uni-ten-degrees {fig=f1-01-ten-degrees width=1}
Nhiệt cho 250 g nước, tính với 4,18 J/(g K). Thanh dưới cùng là kết quả khi cộng 273,15 vào một độ chênh.
:::

::: misconception mis:uni-do-it-again (Luỹ thừa trong tiêu đề không phải là mệnh lệnh)
Hai bảng cùng có một cột cho một hằng số. Tiêu đề thứ nhất là $10^5\,k/\mathrm{s^{-1}}$, tiêu đề thứ hai là $k/(10^{-5}\,\mathrm{s^{-1}})$. Số mũ trong tiêu đề đầu là dương, trong tiêu đề sau là âm. Cả hai cột đều ghi 3,38. Bảng nào có hằng số lớn hơn?

Không bảng nào. Viết mỗi ô thành một phương trình rồi tìm $k$, cả hai đều cho $3{,}38 \times 10^{-5}$ s⁻¹. Với bảng thứ nhất, ai coi luỹ thừa là mệnh lệnh và nhân với $10^5$ sẽ sai mười tỉ lần. "Dời dấu phẩy sang trái" và "dời dấu phẩy sang phải" rất dễ lẫn. Phương trình thì không (@sec:read-the-head).
:::

Có một thói quen giúp tránh cả năm lỗi. Hãy viết đơn vị cạnh mỗi con số *trong lúc* tính, trên giấy, với một gạch phân số dài. Cuối cùng, hãy hỏi xem độ lớn ấy có thể có không.
