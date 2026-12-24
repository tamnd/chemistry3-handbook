---
title: Trạng thái dừng giải được nó
source: content/P4-chemical-kinetics/10-chains/03-the-steady-state-solves-it.md
source_hash: ef468c5b
translator: agent:vi-2026-12
reviewed_by: ""
---

Năm giai đoạn, và hai loại hạt mà chưa ai nhìn thấy: nguyên tử hydrogen và nguyên tử bromine. Bạn không thể để $[\mathrm{H}]$ trong một định luật, vì không ai cân được nó. Định luật năm 1907 chỉ chứa những thứ bạn đặt lên cân được. Vậy hai hạt ẩn phải biến đi.

Công cụ là trạng thái dừng. Mỗi hạt ẩn được tạo ra và bị dùng hết nhanh đến mức nồng độ của nó dừng lại ở một mức, như nước trong một bồn tắm có vòi đang mở và lỗ thoát đang mở. Trong @fig:whl-pipes, mỗi nguyên tử trong hai nguyên tử có một bồn tắm riêng.

::: figure fig:whl-pipes {fig=p4-10-two-hidden-two-equations width=1}
Bản cân đối của hai nguyên tử ẩn. Bên trái là cái tạo ra chúng, bên phải là cái dùng hết chúng. Vòng quay lấy một nguyên tử bromine ra khỏi bồn dưới rồi trả lại, nên nó không làm thay đổi mức ở đó. Chỉ có khởi đầu và kết thúc mới làm thay đổi mức ấy.
:::

## Bảy dòng {#sec:whl-seven-lines}

::: derivation der:whl-1907 (Định luật năm 1907 từ năm giai đoạn) {lean="none: trạng thái dừng là một phép gần đúng, và phần đại số nằm trong bảy dòng"}
Gọi $r$ là tốc độ của $\ce{H2 + Br2 -> 2HBr}$. Phân tử bromine mất đi ở giai đoạn 3. (Khởi đầu và kết thúc lấy đi và trả lại cùng một số, nên chúng triệt tiêu.) Vậy
$$ r = k_3[\mathrm{H}][\mathrm{Br_2}]. $$ {#eq:whl-r3}

*Dòng 1. Bản cân đối của các nguyên tử hydrogen.* Một giai đoạn tạo ra chúng, hai giai đoạn dùng hết chúng:
$$ k_2[\mathrm{Br}][\mathrm{H_2}] = k_3[\mathrm{H}][\mathrm{Br_2}] + k_{-2}[\mathrm{H}][\mathrm{HBr}]. $$

*Dòng 2. Giải nó theo* $[\mathrm{H}]$:
$$ [\mathrm{H}] = \frac{k_2[\mathrm{Br}][\mathrm{H_2}]}{k_3[\mathrm{Br_2}] + k_{-2}[\mathrm{HBr}]}. $$

*Dòng 3. Bản cân đối của các nguyên tử bromine.* Các giai đoạn 2, 3 và −2 dùng hết và tạo ra nguyên tử bromine. Theo dòng 1, ba phần này triệt tiêu. Khởi đầu tạo ra hai nguyên tử, và kết thúc dùng hai nguyên tử:
$$ 2k_1[\mathrm{Br_2}][\mathrm{M}] = 2k_{-1}[\mathrm{Br}]^2[\mathrm{M}]. $$

*Dòng 4. Giải nó theo* $[\mathrm{Br}]$. Hạt thứ ba M triệt tiêu, vì nó giúp cả hai chiều:
$$ [\mathrm{Br}] = \left(\frac{k_1}{k_{-1}}\right)^{1/2}[\mathrm{Br_2}]^{1/2}. $$

*Dòng 5. Đặt dòng 2 vào* @eq:whl-r3:
$$ r = \frac{k_3[\mathrm{Br_2}]\;k_2[\mathrm{Br}][\mathrm{H_2}]}{k_3[\mathrm{Br_2}] + k_{-2}[\mathrm{HBr}]}. $$

*Dòng 6. Chia cả trên và dưới vạch phân số cho* $k_3[\mathrm{Br_2}]$:
$$ r = \frac{k_2[\mathrm{Br}][\mathrm{H_2}]}{1 + \dfrac{k_{-2}[\mathrm{HBr}]}{k_3[\mathrm{Br_2}]}}. $$

*Dòng 7. Đặt dòng 4 vào:*
$$ r = \frac{k_2\,(k_1/k_{-1})^{1/2}\,[\mathrm{H_2}][\mathrm{Br_2}]^{1/2}}{1 + \dfrac{k_{-2}}{k_3}\,\dfrac{[\mathrm{HBr}]}{[\mathrm{Br_2}]}}. $$ {#eq:whl-derived}
:::

Hãy đặt @eq:whl-derived cạnh định luật năm 1907 (@eq:whl-1907). Phần nào cũng có chỗ của nó: hydrogen luỹ thừa một, căn bậc hai của bromine, cái tổng ở dưới vạch phân số, và bromide chia cho bromine. *Tất cả đều ra từ năm giai đoạn.* @fig:whl-lines có cả con đường trên một trang. Hãy che bên phải và thử làm lại.

::: figure fig:whl-lines {fig=p4-10-seven-lines-to-the-law width=1}
Phép suy ra, vẽ thành một tấm bản đồ. Hai bản cân đối cho hai nguyên tử ẩn, và mỗi nguyên tử đi vào chỗ của nó trong tốc độ.
:::

Bây giờ bạn thấy được các hằng số là gì:
$$ k = k_2\left(\frac{k_1}{k_{-1}}\right)^{1/2} = k_2K^{1/2} \qquad\text{và}\qquad 10 = \frac{k_3}{k_{-2}}. $$ {#eq:whl-constants}

Ở đây $K$ là hằng số cân bằng của $\ce{Br2 <=> 2Br}$. Và đây là một điều bất ngờ nho nhỏ. Các nguyên tử bromine đứng ở *cân bằng* của chúng, mặc dù lúc nào cũng có một phản ứng chạy qua chúng. Vòng quay lấy chúng rồi trả lại, và nó không làm xáo trộn cân bằng.

## Số mười nói gì {#sec:whl-ten}

Mười không còn là một con số thêm vào cho khớp nữa. Nó so hai cuộc gặp của một nguyên tử hydrogen. Nếu trên đường đi của nó có bromine nhiều bằng hydrogen bromide thì nó phản ứng với bromine nhiều gấp mười lần. Christiansen nói gần đúng bằng những lời ấy [@christiansen1919]. @fig:whl-ten cho thấy sự lựa chọn ấy dịch đi thế nào.

::: figure fig:whl-ten {fig=p4-10-ten-means-what width=0.8}
Phần các nguyên tử hydrogen đi tiếp với bromine, theo lượng bromide cho mỗi bromine. Ở mười trên một, nó là một nửa. Ở cuối dãy thứ nhất, với 16 trên một, nó là 38 phần trăm.
:::

Phần các nguyên tử hydrogen đi tiếp là
$$ \frac{k_3[\mathrm{Br_2}]}{k_3[\mathrm{Br_2}] + k_{-2}[\mathrm{HBr}]} = \frac{1}{1 + [\mathrm{HBr}]/(10[\mathrm{Br_2}])}. $$
Đó là toàn bộ cái phanh. Hãy nhìn lại @eq:whl-1907: phần dưới vạch phân số của định luật không là gì khác ngoài sự lựa chọn của một nguyên tử. Trong @fig:whl-law-and-points bạn thấy cái giá của nó.

::: figure fig:whl-law-and-points {fig=p4-10-law-and-points width=1}
Tốc độ trong dãy thứ nhất, theo thời gian. Các điểm: độ dốc giữa hai số đọc. Đường liền: định luật. Đường gạch: cũng thế nhưng không có phanh, với cùng lượng hydrogen và bromine. Khoảng cách giữa hai đường là việc của những giai đoạn đi ngược. Các điểm được tính từ [@bodenstein1907], Bảng 4.
:::

Bài báo dùng cùng một số mười ở bốn nhiệt độ từ 225 đến 301 °C, và ở đâu nó cũng khớp. Vậy các giai đoạn 3 và −2 tăng theo nhiệt độ với gần cùng một số lần. Cả hai đều dễ đối với một nguyên tử hydrogen.

## Con số 175 nói gì {#sec:whl-175}

Bài báo có bốn nhiệt độ, và bốn hằng số. Đường thẳng của chúng cho năng lượng hoạt hoá 175 kJ/mol. Chương 5 đã gặp những con số như thế dưới dạng độ dốc. Ở đây bạn có thể tháo một con số ra.

::: example ex:whl-the-constant-175 (Con số 175 có hai phần)
Các hằng số của bài báo là 0,0856; 0,0159; 0,00260 và 0,000324 ở 301,3; 277,5; 251,4 và 225,7 °C. Độ dốc của $\ln k$ theo $1/T$ cho $E_\mathrm{a}$ = 174,7 ± 2,3 kJ/mol.

Theo @eq:whl-constants thì $k = k_2K^{1/2}$. Một tích trong $k$ là một tổng trong $\ln k$, nên
$$ E_\mathrm{a} = E_2 + \tfrac{1}{2}E_\mathrm{bond}. $$

*Liên kết.* Mở một mol $\ce{Br2}$ tốn $2 \times 111{,}87 - 30{,}91 = 192{,}8$ kJ. Một nửa của nó là 96,4. ($E_\mathrm{bond}$ là năng lượng liên kết này.)

*Phần còn lại.* $E_2 = 174{,}7 - 96{,}4 = 78{,}3$ kJ/mol, hay 78. Đây là rào năng lượng của nửa đầu vòng quay.

*Có thể thế không?* Giai đoạn này leo lên 69,8 kJ/mol, và một cái rào không thể thấp hơn đoạn phải leo. Con số 78 qua được phép thử, và còn dư 8 hay 9 cho đường về. Vậy một nguyên tử hydrogen gặp một hydrogen bromide chỉ cần leo 8 hay 9. Chẳng trách cái phanh ăn đến thế.
:::

(Các giá trị nhiệt là cho 25 °C, còn khí ở 225 đến 301 °C. Điều đó làm chúng thay đổi khoảng một kilôjun.)

Một con số đã được đo bằng nhiệt kế và đồng hồ. Hai con số kia đến từ những giá trị nhiệt chẳng liên quan gì đến một tốc độ. Vậy mà chúng khớp nhau. Một cơ chế làm được như thế thì đáng được tin phần nào.

## Chúng ít đến mức nào {#sec:whl-how-few}

Với $K$, bây giờ bạn làm được điều mà năm 1907 không ai làm được: đếm các nguyên tử ẩn. Các bảng nhiệt và entropy cho $K$ = $\qty{1.8e-14}{mol/L}$ ở 301 °C. (F1 và P2 chỉ cách đi từ một bảng đến một hằng số.) Trong dãy thứ nhất, bromine lúc đầu là 0,0131 mol/L. Vậy
$$ [\mathrm{Br}] = \sqrt{\qty{1.8e-14}{} \times \qty{0.0131}{}} = \qty{1.5e-8}{mol/L}, $$
khoảng một nguyên tử cho 860 000 phân tử bromine. Và $k_2 = k/K^{1/2}$ vào khoảng $\qty{1.0e4}{L/(mol.s)}$. Với lượng hydrogen của lần chạy ấy, 0,0251 mol/L, một nguyên tử bromine đợi $1/(k_2[\mathrm{H_2}])$ = 4 mili giây cho đến khi một cuộc gặp thành công. Trong thế giới nhỏ bé của nó, đó là một thời gian dài, với vài chục triệu cuộc gặp.

Nguyên tử hydrogen mà nó để lại sống khoảng một nanô giây. Tỉ số thời gian ấy cũng là tỉ số giữa số lượng của chúng, và đó là @fig:whl-which-end. Tất cả những điều này còn ẩn vào năm 1907, và @fig:whl-thirteen cho thấy phải mất bao lâu.

::: figure fig:whl-thirteen {fig=p4-10-thirteen-years width=1}
Từ một bảng số đến một bánh xe. Định luật năm 1907 đợi lí do của nó mười hai năm. Nguồn: [@bodenstein1907], [@christiansen1919], [@hinshelwood1929], [@nobelchemistry1956].
:::

## Đã chứng minh chưa? {#sec:whl-proved}

Chưa. Năm giai đoạn này *phù hợp với* định luật. Những giai đoạn khác có thể cho cùng định luật ấy, và động học không thấy được sự khác nhau. Thật ra đã có một điều đáng ngờ về khởi đầu: các con số năm 1907 chỉ nói rằng nguyên tử bromine đứng ở cân bằng. Chúng không nói các nguyên tử ấy đến đó bằng cách nào.

Khi ấy bạn làm được gì? Bạn đặt một câu hỏi mà cơ chế có câu trả lời, còn các con số cũ thì không. Bánh xe nói: nếu các nguyên tử đến từ một nơi khác, ví dụ từ ánh sáng, thì nửa trên của định luật phải thay đổi, và *số mười phải ở lại*. Mục tiếp theo làm phép thử này.

::: check chk:the-steady-state-solves-it
1. Giai đoạn nào tạo ra dấu căn trong định luật, và giai đoạn nào tạo ra cái tổng ở dưới vạch phân số?
2. Có người thấy rằng cho thêm argon thì tốc độ không đổi. Điều này có chống lại chữ M ở khởi đầu và ở kết thúc không?
3. Vì sao bạn được phép nói rằng một cái rào 60 kJ/mol cho giai đoạn 2 là không thể có?
4. Trong @fig:whl-check-derive, một dây chuyền có cùng khởi đầu và kết thúc, nhưng sản phẩm của nó không phải là phanh. Những dòng nào trong bảy dòng thay đổi, và định luật là gì?
:::

::: figure fig:whl-check-derive {fig=p4-10-check-derive-the-other width=1}
Dành cho câu hỏi 4 của phần tự kiểm tra. Một dây chuyền tự đặt ra. Hạt mang thứ hai R chỉ nhận $\ce{X2}$, và nó không bao giờ đi ngược lại.
:::
