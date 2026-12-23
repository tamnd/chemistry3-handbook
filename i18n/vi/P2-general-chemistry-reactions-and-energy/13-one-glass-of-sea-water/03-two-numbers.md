---
title: Hai con số
source: content/P2-general-chemistry-reactions-and-energy/13-one-glass-of-sea-water/03-two-numbers.md
source_hash: e8b29ab0
translator: agent:vi-2026-12
reviewed_by: ""
---

Một chai nước đóng nắp ở độ sâu 500 mét bên dưới một con tàu. Nước trong đó ở 7 °C và chịu áp suất lớn. Một giờ sau, nó đứng trên bàn trong một phòng thí nghiệm ấm. Bạn muốn biết pH của nó lúc còn ở dưới kia, và lượng carbonate. Bạn sẽ làm thế nào?

Bạn có thể cho máy đo pH vào chai. Nhưng nhiệt độ làm cân bằng chuyển dịch, áp suất cũng vậy. Nước trên bàn có pH khác nước ở dưới kia, dù không một nguyên tử nào đi vào hay đi ra. Bạn cần một thứ không thay đổi trên đường đi lên.

Thứ không thay đổi là *số đếm*. Chỉ cần hai phép đếm.

**Tổng lượng carbon.** Trong phòng thí nghiệm, một cỗ máy kín cho acid mạnh vào nước. Toàn bộ carbonate và hydrogencarbonate biến thành carbon dioxide. Một dòng khí không có carbon dioxide cuốn nó ra, rồi máy giữ nó lại và đếm. Máy đếm bằng dòng điện, mỗi phân tử một electron, và nó phân biệt được 2000 với 2002. Con số bạn có là
$$ C_\mathrm{T} = [\ce{CO2}] + [\ce{HCO3-}] + [\ce{CO3^2-}]. $$ {#eq:sea-total-carbon}
Nhiệt có thể biến dạng này thành dạng kia. Nó không thể làm tổng thay đổi.

**Độ kiềm.** Một nhà hoá học lấy phần nước thứ hai và cho acid nhỏ từ từ từ buret xuống, cho đến khi mọi base đã nhận đủ phần của mình. Lần này thứ được đếm là proton. Hydrogencarbonate nhận một, carbonate nhận hai, borate một và hydroxide một:

::: definition def:sea-alkalinity (Độ kiềm) {lean="none: đây là một định nghĩa, không có gì để chứng minh"}
**Độ kiềm** của một loại nước biển là lượng proton mà các base trong một kilôgam nước ấy nhận được, cho đến khi toàn bộ carbon của nó là $\ce{CO2}$ và toàn bộ boron của nó là $\ce{B(OH)3}$. Những proton tự do đã có sẵn thì bị trừ đi:
$$ A_\mathrm{T} = [\ce{HCO3-}] + 2[\ce{CO3^2-}] + [\ce{B(OH)4-}] + [\ce{OH-}] - [\ce{H+}]. $$ {#eq:sea-alkalinity}
:::

(Định nghĩa đầy đủ có thêm vài thành phần nữa, chẳng hạn phosphate và silicate [@dickson2007]. Ở mặt nước ngoài khơi chúng nhỏ, và ta bỏ qua chúng.)

Hãy nhìn vế phải. Bạn đã gặp nó rồi. Nó là tổng của các ion lấp khoảng hở nhỏ ở @sec:sea-small-gap. Các ion lớn định ra khoảng hở, vậy chúng định ra độ kiềm. Vì thế độ kiềm không đổi khi chai nước ấm lên, và cũng không đổi khi carbon dioxide đi vào hay đi ra. @fig:sea-alkalinity-as-charge đặt hai phép đếm cạnh nhau.

::: figure fig:sea-alkalinity-as-charge {fig=p2-13-alkalinity-as-charge width=1}
Cùng một kilôgam nước, đếm hai lần. Các con số tính bằng micromol, cho trung bình của mười chuyến đi cuối trong chuỗi số đo. Hai phép đếm không nhìn thấy cùng những thứ như nhau, và vì thế ta cần cả hai.
:::

## Từ hai con số đến tất cả {#sec:sea-solve}

Trong hai số đếm không có pH, cũng không có lượng carbonate. Làm sao tìm ra chúng? Ta có bảy lượng chưa biết: ba của carbon, hai của boron, $\ce{OH-}$ và $\ce{H+}$. Vậy ta cần bảy phương trình. Chúng đây.

::: derivation der:sea-carbonate-system (Từ hai số đếm đến pH)
Viết $h$ thay cho $[\ce{H+}]$. Mỗi lượng chất ở đây là một con số thuần tuý, tính bằng mol cho một kilôgam. Trong nước biển có nhiệt độ và độ muối đã biết, bốn cân bằng đều đúng, với các hằng số có trong bảng:
$$ K_1 = \frac{h\,[\ce{HCO3-}]}{[\ce{CO2}]}, \quad K_2 = \frac{h\,[\ce{CO3^2-}]}{[\ce{HCO3-}]}, \quad K_\mathrm{B} = \frac{h\,[\ce{B(OH)4-}]}{[\ce{B(OH)3}]}, \quad K_\mathrm{W} = h\,[\ce{OH-}]. $$
Tổng lượng boron $B_\mathrm{T}$ suy ra từ độ muối, vì boron thuộc vào cùng một công thức pha.

1. *Viết mọi dạng carbon theo một dạng.* Hai phương trình đầu cho $[\ce{HCO3-}] = K_1[\ce{CO2}]/h$ và $[\ce{CO3^2-}] = K_1K_2[\ce{CO2}]/h^2$. Thay chúng vào @eq:sea-total-carbon và rút ra $[\ce{CO2}]$. Rồi quay lại, và bạn có
$$ [\ce{HCO3-}] = C_\mathrm{T}\,\frac{K_1 h}{h^2 + K_1 h + K_1K_2}, \qquad [\ce{CO3^2-}] = C_\mathrm{T}\,\frac{K_1K_2}{h^2 + K_1 h + K_1K_2}. $$ {#eq:sea-shares}
2. *Làm như thế với boron.* Nó chỉ có hai dạng, nên $[\ce{B(OH)4-}] = B_\mathrm{T}K_\mathrm{B}/(K_\mathrm{B} + h)$.
3. *Thay tất cả vào độ kiềm.* Chỉ còn lại $h$:
$$ A_\mathrm{T} = C_\mathrm{T}\,\frac{K_1 h + 2K_1K_2}{h^2 + K_1 h + K_1K_2} + \frac{B_\mathrm{T}K_\mathrm{B}}{K_\mathrm{B} + h} + \frac{K_\mathrm{W}}{h} - h. $$ {#eq:sea-balance}
4. *Có một nghiệm chứ không phải hai.* Cho $h$ tăng khi $C_\mathrm{T}$ không đổi. Trong nước có nhiều proton hơn thì mỗi base đang giữ nhiều proton hơn và nhận thêm được ít hơn. Vậy vế phải giảm, từ một số rất lớn xuống đến dưới không. Nó đi qua giá trị đo được đúng một lần.
:::

::: lean der:sea-carbonate-system
**Máy tính đã kiểm tra điều này.** Lean lấy bốn cân bằng, hai tổng và độ kiềm, rồi kiểm tra @eq:sea-balance. Sau đó nó kiểm tra bước 4: với mỗi tổng lượng carbon và mỗi độ kiềm, có đúng một $h$ lớn hơn không, chứ không phải hai. Nó coi các hằng số là đã cho, và nó không biết gì về phosphate và silicate, những thứ ta đã bỏ qua.
:::

Cách làm giống như với một acid yếu ở @sec:pro-one-root: không có gì mất đi, các điện tích cân nhau, các cân bằng đều đúng. Phương trình thì dài hơn. Nhưng bước 4 nói rằng bạn không cần một công thức cho nghiệm. Bạn có thể *lùng* nó.

## Cuộc đi lùng {#sec:sea-hunt}

::: example ex:sea-two-numbers (Biển gần Hawaii năm 2023)
Trung bình của mười chuyến đi cuối là $C_\mathrm{T} = 2002{,}2$ và $A_\mathrm{T} = 2304{,}7$, cả hai tính bằng µmol/kg, ở 25,75 °C và độ muối 35,00. Cho thứ nước này, cuốn hướng dẫn [@dickson2007] cho $\mathrm{p}K_1 = 5{,}841$, $\mathrm{p}K_2 = 8{,}954$, $\mathrm{p}K_\mathrm{B} = 8{,}589$, $\mathrm{p}K_\mathrm{W} = 13{,}188$ và $B_\mathrm{T} = 415{,}8$ µmol/kg.

pH chắc chắn nằm giữa 7 và 9. Hãy thử số ở giữa. Ở pH 8,0, vế phải của @eq:sea-balance là 2281. Số này nhỏ hơn 2305 đo được, vậy pH phải cao hơn. Bây giờ nó nằm giữa 8 và 9. Hãy thử 8,5, và cứ thế:

| bước | pH nằm giữa | thử | điện tích, µmol/kg | vậy pH |
| --- | --- | --- | --- | --- |
| 1 | 7 và 9 | 8,000 | 2281 | cao hơn |
| 2 | 8 và 9 | 8,500 | 2726 | thấp hơn |
| 3 | 8 và 8,5 | 8,250 | 2467 | thấp hơn |
| 4 | 8 và 8,25 | 8,125 | 2366 | thấp hơn |
| 5 | 8 và 8,125 | 8,063 | 2321 | thấp hơn |
| 6 | 8 và 8,063 | 8,031 | 2300 | cao hơn |

Mỗi bước cắt khoảng còn lại làm đôi, như bạn thấy ở bên phải @fig:sea-solver-steps. Sau 12 bước, khoảng ấy rộng 0,0005, và trong đó là pH = 8,038. Với $h$ này, @eq:sea-shares cho 1776 hydrogencarbonate, 215 carbonate và 11 carbon dioxide, tính bằng µmol/kg.
:::

::: figure fig:sea-solver-steps {fig=p2-13-solver-steps width=1}
Cuộc đi lùng pH. Bên trái: đường cong là vế phải của @eq:sea-balance, và các chấm là các bước 1 đến 4 trong bảng. Bên phải: khoảng còn lại trước mỗi bước.
:::

Kết quả có đúng không? Ta kiểm tra được. Trong 244 chuyến đi, người ta còn đo pH bằng một cách thứ hai, với một chất màu đổi màu theo pH. Những người giữ chuỗi số đo cũng đã tính pH từ hai số đếm, và hiệu của hai giá trị ấy trung bình là 0,0003. Với các hằng số của chương này, nó là 0,0013. Ở một cặp riêng lẻ, hai giá trị thường khác nhau 0,007. Vậy hai cách làm khác nhau đi đến cùng một chỗ.

## Nếu bạn quên mất một thứ? {#sec:sea-forget}

Boron là một nguyên tố hiếm trong biển. Mỗi kilôgam có 0,4 mmol. Có thể bỏ nó đi cho đỡ việc không? @fig:sea-other-weak-acids cho thấy khi đó ta được gì.

::: figure fig:sea-other-weak-acids {fig=p2-13-other-weak-acids width=1}
Cũng hai con số đo được ấy, giải ba lần. Ở hàng cuối, borate cũng bị bỏ qua, và các hằng số là của nước tinh khiết ở 25 °C: 6,35; 10,33 và 14,00.
:::

Khi không có borate, ta đổ 91 µmol proton của nó sang cho carbonate, và pH cùng lượng carbonate ra cao quá. Lượng carbonate sai 39 phần trăm. Một phần nhỏ của tổng có thể là một phần lớn của thứ bạn đang tìm. Với các hằng số của nước tinh khiết, pH sai một đơn vị rưỡi. Đó là cách thường gặp để một phương pháp đúng cho ra một con số sai.

## Hai cái núm vặn {#sec:sea-two-knobs}

Khi đã quen nghĩ bằng hai số đếm thì chuyện của biển trở nên đơn giản. Bất cứ điều gì xảy ra với carbon của nó cũng là một bước đi trên một tấm bản đồ (@fig:sea-two-knobs).

::: figure fig:sea-two-knobs {fig=p2-13-two-knobs width=1 interactive=sea-map}
pH vẽ thành bản đồ, ở 25,75 °C và độ muối 35. Dọc theo mỗi đường xiên, pH như nhau. Các mũi tên dài ứng với 50 µmol/kg carbon, nhiều hơn hẳn lượng mà một năm mang đến. Tính từ @eq:sea-balance.
:::

*Khí đi vào.* Tổng lượng carbon tăng, độ kiềm giữ nguyên. Bạn đi sang phải, và pH giảm.

*Một chiếc vỏ sò tan.* Mỗi $\ce{CaCO3}$ mang đến một carbon và một carbonate, và carbonate nhận được *hai* proton. Vậy bạn đi một bước sang phải và hai bước lên trên. pH tăng.

*Một chiếc vỏ sò được làm ra.* Bạn đi ngược lại đúng con đường ấy, và pH giảm. Bạn có ngạc nhiên không? Một con vật xây vỏ làm cho nước quanh nó có tính acid hơn một chút, vì nó lấy đi một base:
$$ \ce{Ca^2+ + 2HCO3- -> CaCO3 + CO2 + H2O}. $$

Trên bản đồ bạn thấy ba mũi tên không song song. Vậy người có cả hai con số nói được *chuyện gì* đã xảy ra với nước, chứ không chỉ biết là có chuyện. Nếu chỉ có pH thì bạn không phân biệt được một chiếc vỏ mới làm ra với một lượng khí đã đi vào.

::: simulation sim:sea-glass-of-sea (Cốc nước biển của riêng bạn) {sim=glass-of-sea}
Chương trình đi lùng thay bạn. Cho nó hai trong bốn con số, là độ kiềm, tổng lượng carbon, pH và carbon dioxide của không khí, thì nó in ra tất cả những số còn lại. Không cho số nào thì nó lấy nước biển gần Hawaii.

- Làm lạnh chai nước đóng kín xuống 7 °C với `-t 7`. Hai số đếm giữ nguyên. pH thay đổi ra sao?
- Đặt nước dưới không khí có 800 phần triệu atmosphere carbon dioxide, với `-alkalinity 2304.7 -air 800`. Trong 215 µmol/kg carbonate còn lại bao nhiêu?
- Quên borate với `-borate=false`, hoặc lấy các hằng số sai với `-pure -t 25`, rồi so với @fig:sea-other-weak-acids.
:::

::: check chk:two-numbers
1. Một cốc nước biển ấm lên dưới nắng. Không có khí nào đi vào hay đi ra. Những thứ nào sau đây thay đổi: pH, tổng lượng carbon, độ kiềm, lượng carbonate?
2. Bạn thêm 10 µmol $\ce{NaHCO3}$ vào một kilôgam nước biển. Tổng lượng carbon và độ kiềm tăng bao nhiêu?
3. Trong cuộc đi lùng, cần mấy bước để khoảng còn lại hẹp hơn 0,01, nếu lúc đầu nó rộng 2?
4. Sau một cơn bão, tổng lượng carbon của một cái vịnh tăng thêm 30 và độ kiềm tăng thêm 60 µmol/kg. Có thể chuyện gì đã xảy ra?
:::
