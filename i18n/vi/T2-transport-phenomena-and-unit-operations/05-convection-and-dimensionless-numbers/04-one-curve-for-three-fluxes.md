---
title: Một đường cong cho ba dòng truyền
source: content/T2-transport-phenomena-and-unit-operations/05-convection-and-dimensionless-numbers/04-one-curve-for-three-fluxes.md
source_hash: a74bd4a3
translator: agent:vi-2026-12
reviewed_by: ""
---

Một dòng chảy cọ vào bức vách, làm nó nguội và làm nó khô. Bạn có thể đo từng việc bằng một dụng cụ riêng. Có cần cả ba không?

## Một phần nước, ba món hàng {#sec:cnv-one-parcel}

Hãy nhìn một cái xoáy gần vách. Nó mang một phần nước từ giữa ống đến. Phần nước ấy nhanh, nó lạnh, và có ít đường. Nó chạm vào lớp yên tĩnh trong chốc lát rồi lại đi. Nó đã chở những gì? Nó trao bớt động lượng, nhận thêm một ít nhiệt, và nhận thêm một ít đường. Một phần nước, ba món hàng (@fig:cnv-three-fluxes-one-pipe).

::: figure fig:cnv-three-fluxes-one-pipe {fig=t2-05-three-fluxes-one-pipe width=1}
Cùng một bức vách và cùng những cái xoáy, vẽ ba lần. Động lượng đi từ dòng chảy vào vách, nhiệt đi từ vách ấm vào dòng chảy, và phân tử đi từ vách ướt hay vách bằng đường vào dòng chảy.
:::

Hãy gắn cho nó một con số. Mật độ dòng nào cũng là một tốc độ nhân với một món hàng. Với nhiệt, món hàng của một mét khối là $\rho c_p\,\Delta T$. Vậy $h/(\rho c_p)$ là một tốc độ. Trong cái ống của chúng ta, nó là 0,70 mm/s. Như thể mỗi giây có một lớp nước dày 0,70 mm đi từ giữa ống ra vách và nhận lấy nhiệt độ của vách. Với động lượng, món hàng của một mét khối là $\rho\bar u$, và tốc độ là $\tau_\mathrm s/(\rho\bar u) = \tfrac f8\bar u$, tức là 2,7 mm/s. Với phân tử, tốc độ là $k$.

Ba tốc độ ấy không bằng nhau. Các xoáy thì chung cho cả ba, nhưng lớp yên tĩnh ở cuối quãng đường thì không. Khi $\mathrm{Pr}$ lớn hơn 1, nhiệt đi qua lớp ấy chậm hơn động lượng. Các giá trị đo được cho thấy một luỹ thừa hai phần ba bù lại được chỗ này.

$$ \frac f8 \;\approx\; \frac{h}{\rho c_p\bar u}\,\mathrm{Pr}^{2/3} \;\approx\; \frac{k}{\bar u}\,\mathrm{Sc}^{2/3} . $$ {#eq:cnv-analogy}

Đó là **sự tương tự của ba dòng truyền**. Hai số hạng bên phải có tên ngắn là $j$. Đây cũng là một công thức thực nghiệm, và nó đúng cho *ma sát ở một bức vách nhẵn* trong dòng chảy rối. Nói bằng một câu: ai biết một trong ba thì biết cả hai cái kia.

::: figure fig:cnv-common-curve {fig=t2-05-common-curve width=1}
Một đường cong cho ba dòng truyền. Các điểm là $f/8$, lấy từ ma sát trong năm cái ống với nước và không khí [@stantonpannell1914]. Đường kẻ là $j$, lấy từ công thức thực nghiệm cho nhiệt, @eq:cnv-pipe. Không ai dời đường kẻ đến các điểm. Các điểm nằm từ 5 % ở dưới đường đến 17 % ở trên đường.
:::

Cái ống của chúng ta cho thấy điều đó. Từ ma sát, $f/8$ = 0,0033. Từ nhiệt, $j$ = 0,0032. Số thứ nhất đo bằng áp kế, số thứ hai đo bằng nhiệt kế.

::: example ex:cnv-friction-to-heat (Tìm nhiệt bằng áp kế)
Một áp kế gắn ở cái ống của @ex:cnv-one-pipe cho biết thành ống ghì nước lại với $\tau_\mathrm s$ = 2,1 Pa. $h$ bằng bao nhiêu?

Trước hết là hệ số ma sát: $f/8 = \tau_\mathrm s/(\rho\bar u^2) = 2{,}1/(998\times0{,}80^2)$ = 0,0033. Rồi giải @eq:cnv-analogy theo $h$:
$$ h = \frac f8\,\rho c_p\bar u\,\mathrm{Pr}^{-2/3} = \qty{0.0033}{}\times998\times4180\times\qty{0.80}{}\times\qty{0.273}{} = \qty{3000}{W/(m^2 K)} . $$

*Nhìn lại.* Đường cong cho nhiệt đã cho 2900. Chưa ai làm nóng cái ống cả.
:::

## Một bằng chứng treo trên tường {#sec:cnv-wet-cloth}

Có một dụng cụ nhỏ sống nhờ sự tương tự này. Hai nhiệt kế giống nhau treo cạnh nhau trong không khí chuyển động. Một cái mặc bao vải ướt. Nó chỉ nhiệt độ thấp hơn, và cứ đứng yên ở đó (@fig:cnv-wet-and-dry-thermometer). Nhiệt độ ấy là **nhiệt độ bầu ướt** [@wikipediawetbulb2026].

::: figure fig:cnv-wet-and-dry-thermometer {fig=t2-05-wet-and-dry-thermometer width=1}
Hai nhiệt kế trong cùng một làn gió. Miếng vải hút nước từ một cái cốc nhỏ. Trong không khí 25 °C có độ ẩm tương đối 50 phần trăm, cái ướt chỉ 17,6 °C theo mô hình của chúng tôi.
:::

Vì sao nó dừng ở 17,6 °C? Hai dòng truyền gặp nhau ở miếng vải. Nước bay hơi, và việc ấy lấy nhiệt khỏi miếng vải. Miếng vải lạnh hơn không khí, và thế là nhiệt từ không khí chảy vào nó. Nó càng lạnh thì nhiệt vào càng nhiều và nước đi càng ít. Ở một nhiệt độ nào đó hai bên bằng nhau, và không còn gì thay đổi (@fig:cnv-two-fluxes-balance). Đây là trạng thái dừng chứ không phải cân bằng, vì nước vẫn tiếp tục bay hơi.

::: figure fig:cnv-two-fluxes-balance {fig=t2-05-two-fluxes-balance width=1}
Hai mật độ dòng ở miếng vải theo nhiệt độ của nó, cho không khí 25 °C và 50 phần trăm. Nhiệt đi vào giảm khi nhiệt độ tăng, còn nhiệt mà hơi nước mang đi thì tăng. Chúng cắt nhau ở 17,6 °C. Do tính ra, với $h$ = 40 W/(m² K).
:::

::: derivation der:cnv-wet-bulb (Cân bằng ở miếng vải ướt) {lean="none: cân bằng của hai công thức thực nghiệm"}
1. Nhiệt đi vào mỗi mét vuông là $h\,(T - T_\mathrm w)$.
2. Nước đi ra với mật độ dòng $k\rho\,(\omega_\mathrm w - \omega)$. Ở đây $\omega$ là dung ẩm của không khí (@def:vap-humidity-ratio), $\omega_\mathrm w$ là dung ẩm của không khí ẩm ngay sát miếng vải, nơi không khí đầy hơi nước, và $\rho$ là khối lượng riêng của không khí. Mỗi kilôgam nước ấy lấy đi nhiệt $\Delta_\mathrm{vap}h$.
3. Ở trạng thái dừng, hai bên bằng nhau: $h\,(T - T_\mathrm w) = k\rho\,\Delta_\mathrm{vap}h\,(\omega_\mathrm w - \omega)$.
4. Sự tương tự cho $h/k = \rho c_p\,(\mathrm{Sc}/\mathrm{Pr})^{2/3}$. Hãy đặt vào. Khối lượng riêng biến mất, và tốc độ của không khí cũng thế:
$$ T - T_\mathrm w = \frac{\Delta_\mathrm{vap}h}{c_p\,(\mathrm{Sc}/\mathrm{Pr})^{2/3}}\,(\omega_\mathrm w - \omega) . $$ {#eq:cnv-wet-bulb}
:::

Hãy xem cái gì *không* có trong phương trình này. Không có tốc độ, không có kích thước của nhiệt kế, không có $h$. Gió nhanh hơn thì mang đến nhiều nhiệt hơn và lấy đi nhiều hơi nước hơn, cả hai theo cùng một hệ số. Vì thế dụng cụ này chỉ như nhau trong gió nhẹ và trong bão, và không ai phải đo gió. Nếu không có sự tương tự thì đây sẽ là một điều kì lạ.

Với nước trong không khí, $\mathrm{Sc}$ là 0,61 và $\mathrm{Pr}$ là 0,71. Hệ số là 0,90, gần 1 đến mức người ta dễ quên nó. Với những cặp khác thì không như thế. Với hơi của một dung môi nặng, $\mathrm{Sc}$ vào khoảng 2.

::: example ex:cnv-wet-cloth (Ba ngày mùa hè)
Phương trình có $T_\mathrm w$ ở cả hai vế, vì $\omega_\mathrm w$ phụ thuộc vào nó. Vậy hãy đoán, tính hai vế, rồi đoán lại. Với 25 °C và 50 phần trăm, $\omega$ là 0,0099. Hãy thử 17,6 °C. Ở đó, áp suất hơi của nước là 2,01 kPa [@iapws2012], nên $\omega_\mathrm w$ là 0,0126, và hiệu là 0,00273. Vế nhiệt cho $1006\times0{,}90\times7{,}4$ = 6700 J với mỗi kilôgam không khí, vế nước cho $2{,}46\times10^6\times0{,}00273$ = 6700 J. Đoán đúng rồi.

| Không khí | Độ ẩm | Vải ướt |
| ---: | ---: | ---: |
| 25 °C | 50 % | 17,6 °C |
| 35 °C | 20 % | 18,2 °C |
| 35 °C | 80 % | 31,7 °C |

*Nhìn lại.* Vào ngày nóng và khô, miếng vải mát gần như vào ngày dễ chịu. Vào ngày nóng và ẩm, nó chẳng giúp được mấy. Khăn ướt quấn quanh bình nước có ích ở sa mạc chứ không có ích trong rừng mưa.
:::

::: figure fig:cnv-wet-bulb {fig=t2-05-wet-bulb width=1 interactive=cnv-wet-bulb}
Nhiệt độ của miếng vải ướt cho không khí 15, 25, 35 và 45 °C, theo độ ẩm tương đối. Tính bằng @eq:cnv-wet-bulb. Trên màn hình, hai thanh trượt chọn không khí, và hai mật độ dòng ở miếng vải thay đổi theo.
:::

Giản đồ không khí ẩm có gần như cùng các con số. Nó được vẽ cho một quá trình khác, trong đó một luồng không khí nhận đầy hơi nước mà không có nhiệt nào từ bên ngoài. Cân bằng ấy là @eq:cnv-wet-bulb với hệ số 1, và nó cho 17,9 °C thay vì 17,6 °C. Với nước trong không khí, hai nhiệt độ gần nhau là do may mắn, vì $\mathrm{Sc}$ và $\mathrm{Pr}$ gần nhau.

## Nơi đường cong kết thúc {#sec:cnv-limits}

Sự tương tự nói về những phần chất lưu chạm vào vách. Có ba trường hợp không khớp.

*Vật có vùng xoáy ở phía sau.* Đằng sau một quả cầu trong gió có một vùng không khí chậm và rối. Áp suất phía sau quả cầu thấp hơn phía trước, và điều đó kéo quả cầu lại. Sức kéo ấy là một phần của lực cản, và không phần không khí nào chạm vào vách chở nó cả (@fig:cnv-where-the-analogy-fails). Vì thế toàn bộ lực cản không cho bạn biết gì về $h$. Nhiệt và phân tử thì vẫn đi cùng nhau.

::: figure fig:cnv-where-the-analogy-fails {fig=t2-05-where-the-analogy-fails width=1}
Bên trái là một tấm phẳng nằm dọc theo gió: toàn bộ lực cản là ma sát, và sự tương tự dùng được. Bên phải là một quả cầu: phần lớn lực cản là sức kéo của áp suất trong vùng xoáy phía sau.
:::

*Dòng chảy êm trong ống.* Ở đó không có xoáy. Hệ số ma sát là $f = 64/\mathrm{Re}$, và với một ống dài có thành ở một nhiệt độ, lí thuyết cho $\mathrm{Nu}$ = 3,66 ở mọi tốc độ [@lienhard2024]. Với không khí ở $\mathrm{Re}$ = 1000, phần ma sát là 0,0080 còn $j$ là 0,0041. Hai số lệch nhau hai lần.

*Kim loại lỏng.* Nó dẫn nhiệt tốt đến nỗi $\mathrm{Pr}$ gần 0,01. Ở đó nhiệt không cần xoáy, và nó chạy trước động lượng. Đường cong chưa bao giờ được đo cho trường hợp này.

Vách nhám cũng thuộc danh sách này. Những mấu nhỏ vướng vào dòng chảy và làm ma sát tăng nhiều hơn nhiệt.

::: check chk:one-curve-for-three-fluxes
1. Vì sao nhiệt kế ướt chỉ cùng một giá trị khi gió nhanh gấp đôi?
2. Độ ẩm tương đối là 100 phần trăm. Nhiệt kế ướt chỉ bao nhiêu, và vì sao?
3. Trong một ống nhẵn có không khí chảy rối, $f$ là 0,024. $j$ cho nhiệt bằng bao nhiêu, và cho hơi nước từ một thành ướt bằng bao nhiêu?
4. Một người bạn đo lực của gió lên một quả cầu rồi tính $h$ từ đó. Kết quả quá lớn hay quá nhỏ?
:::
