---
title: Bay, quay, dao động
source: content/Q2-computational-chemistry/06-from-one-molecule-to-a-mole/03-fly-turn-shake.md
source_hash: "b87f4dfc"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở ô Dự đoán, bạn đã đoán gì cho nitơ? Bây giờ ta cộng lại. Bạn cần ba thứ đầu vào, và chương trình nào cũng in ra đủ cả ba: khối lượng, các hằng số quay, và danh sách các sóng. Phần còn lại là việc của một máy tính bỏ túi.

## Ba tổng {#sec:ens-three-sums}

Tập P6 tìm ra entropy của một chất khí bằng cách đếm số cách chia năng lượng (@eq:mon-sackur-tetrode, @eq:stp-rot-entropy, @eq:stp-vib-entropy). Ở đây, ta lấy các kết quả ấy và viết chúng cho những con số của một kết quả in ra.

::: law law:ens-parts (Entropy gồm ba phần) {lean="none: nó cộng ba kết quả của P6, còn độ lớn của hằng số khí và của hằng số Planck là do người ta đo hoặc định ra"}
Một chất khí loãng gồm những phân tử đều có một hình dạng cứng thì có entropy $S = S_\mathrm{fly} + S_\mathrm{turn} + S_\mathrm{shake}$ với
$$ S_\mathrm{fly} = R\left[\ln\left(\frac{(2\pi m kT)^{3/2}}{h^3}\,\frac{kT}{p}\right) + \frac52\right], $$ {#eq:ens-fly}
$$ S_\mathrm{turn} = R\left[\ln\frac{kT}{s\,hcB} + 1\right] \quad\text{hoặc}\quad R\left[\ln\left(\frac{\sqrt\pi}{s}\sqrt{\frac{(kT/hc)^3}{B_1B_2B_3}}\right) + \frac32\right], $$ {#eq:ens-turn}
$$ S_\mathrm{shake} = R\sum_i\left[\frac{x_i}{\mathrm e^{x_i}-1} - \ln\left(1-\mathrm e^{-x_i}\right)\right], \qquad x_i = \frac{hc\tilde\nu_i}{kT}. $$ {#eq:ens-shake}
Các chỉ số fly, turn và shake là bay, quay và dao động. Ở đây $m$ là khối lượng của một phân tử, $p$ là áp suất, và $s$ là số cách quay đưa về cùng một hình ảnh. Dạng thứ nhất của phần quay dành cho một hàng nguyên tử thẳng với một hằng số $B$. Dạng thứ hai dành cho mọi phân tử khác, với ba hằng số.
:::

Các công thức này trông dài. Ở 298,15 K và 1 bar, chúng co lại. Năng lượng $kT$ lớn bằng $hc\tilde\nu$ của một sóng 207,22 cm⁻¹, nên *207,22 cm⁻¹ là thước đo của một ngày ấm*. Mọi thứ trong kết quả in ra là lớn hay nhỏ khi so với nó. Với chuyển động bay, mọi hằng số gộp lại thành một con số:
$$ S_\mathrm{fly} = \left(\qty{12.472}{}\,\ln\frac{M}{\qty{1}{u}} + \qty{108.86}{}\right)\,\unit{J/(mol K)} \quad\text{ở 298,15 K và 1 bar.} $$ {#eq:ens-fly-handy}

::: figure fig:ens-flight-from-a-mass {fig=q2-06-flight-from-a-mass width=1}
Entropy của chuyển động bay ở 298,15 K và 1 bar theo khối lượng. Trục khối lượng là trục logarit, và trên đó định luật là một đường thẳng. Mỗi lần khối lượng tăng gấp đôi thì thêm 8,64 J/(mol K), dù phân tử trông thế nào đi nữa.
:::

Một phân tử argon và một phân tử propene có khối lượng gần bằng nhau, nên entropy của chuyển động bay cũng gần bằng nhau. Chuyển động bay không hỏi đến hình dạng.

::: example ex:ens-nitrogen (Nitơ với máy tính bỏ túi)
Nitơ có $M = \qty{28.006}{u}$, $B = \qty{1.9896}{cm^{-1}}$, $s = 2$ và một sóng [@huberherzberg2026]. Mọi giá trị đều ở 298,15 K và 1 bar.

*Bay.* $\ln 28{,}006 = 3{,}3324$, nên $S_\mathrm{fly} = 12{,}472\times3{,}3324 + 108{,}86 = \qty{150.42}{J/(mol K)}$.

*Quay.* $207{,}22/(2\times1{,}9896) = 52{,}076$, và logarit của nó là 3,9527. Vậy $S_\mathrm{turn} = \qty{8.3145}{J/(mol K)}\times(3{,}9527 + 1) = \qty{41.18}{J/(mol K)}$.

*Dao động.* Dải nằm ở $\qty{2330}{cm^{-1}}$, nên $x = 2330/207{,}22 = 11{,}24$. Khi đó $S_\mathrm{shake} = 8{,}3145\times(12{,}24\,\mathrm e^{-11{,}24}) = \qty{0.001}{J/(mol K)}$, vì $\mathrm e^{-x}$ nhỏ đến nỗi cả hai số hạng của @eq:ens-shake co lại thành nó.

*Tổng.* $150{,}42 + 41{,}18 + 0{,}00 = \qty{191.60}{J/(mol K)}$. Bảng ghi 191,61 [@cox1989].

*Nhìn lại.* Chuyển động bay chiếm gần bốn phần năm của tất cả. Dao động không cho gì: vào một ngày ấm, $\ce{N2}$ đứng ở mức thấp nhất của nó. Nếu bạn đã đoán là "nó dao động" thì nhiều người cũng đoán như bạn, nhưng sóng ấy cứng quá nhiều.
:::

Cũng tổng ấy viết bằng Go thì ngắn bằng ví dụ. Hàm này lo phần bay:

```go file=examples/Q2/states/states.go region=flight
// Flight gives the entropy in J/(mol K) of a gas that only flies: mass in u, T in K, pressure in Pa.
func Flight(mass, T, pressure float64) float64 {
    wave := math.Pow(2*math.Pi*mass*dalton*boltzmann*T, 0.5) / planck
    room := boltzmann * T / pressure
    return R * (math.Log(wave*wave*wave*room) + 2.5)
}
```

Một tệp sáu dòng đi vào, và cả con đường từ $E$ đến $G$ đi ra. Ta chạy nó trong thư mục `examples`:

```text
$ go run ./Q2/cmd/06-staircase Q2/data/06-nitrogen.txt
nitrogen
  E at the minimum             0.0 kJ/mol
  zero point                  13.9
  heat with pV                 8.7
  H                           22.6
  -T S                       -57.1
  G                          -34.5
  S = 150.42 flight + 41.18 turn + 0.00 shaking = 191.60 J/(mol K)
  with the mixing rule S = 191.60 J/(mol K) and G = -34.5 kJ/mol
```

Năng lượng bằng không vì ta tính từ đáy thung lũng. Dòng cuối dành cho @sec:ens-soft, và một phân tử cứng thì không để ý đến nó.

## Hình dạng của vật {#sec:ens-shape}

::: figure fig:ens-turn-from-a-shape {fig=q2-06-turn-from-a-shape width=1}
Ba phân tử ở cùng một tỉ lệ, với các hằng số quay của chúng [@cccbdb2022; @huberherzberg2026] và entropy mà các hằng số ấy cho. Một hàng nguyên tử thẳng có một hằng số, còn nước có ba. Một trục có các nguyên tử nặng ở xa nó thì có hằng số nhỏ. Hằng số nhỏ nghĩa là bậc hẹp, nhiều trạng thái và nhiều entropy hơn.
:::

Chương trình có các hằng số quay từ chỗ của các nguyên tử và khối lượng của chúng. Vậy sai số của một độ dài liên kết đi vào đó. Điều ấy quan trọng đến đâu? $B$ đi theo $1/r^2$. Nếu một liên kết dài quá 1 %, thì $B$ của $\ce{N2}$ nhỏ quá 2 %, và entropy tăng $R\times0{,}02 = 0{,}17$ J/(mol K). Đó là 0,05 kJ/mol trong $TS$. *Sai số thường gặp của một cấu trúc không làm hại một entropy.*

Con số $s$ thì làm hại nhiều hơn. Nước cho cùng một hình ảnh khi không quay và sau nửa vòng quay, nên $s = 2$. Ammonia có ba cách cho cùng một hình ảnh, và methane có mười hai. Mỗi trường hợp tốn $R\ln s$.

::: figure fig:ens-count-equal-turns {fig=q2-06-count-equal-turns width=1}
Có bao nhiêu cách quay đưa về cùng một hình ảnh? Nước có 2, ammonia có 3, methane có 12. Entropy thấp đi $R\ln s$, tức là 5,8, 9,1 và 20,7 J/(mol K).
:::

Chương trình tìm $s$ từ tính đối xứng của cấu trúc trong tệp của nó, và nói ra điều đó trong kết quả. Chẳng hạn, trang của `xtb` in một dòng "symmetry" và một dòng "rotational number" [@xtbhessian2026]. Nếu phân tử methane của bạn hơi méo, đến nỗi chương trình không tìm thấy tính đối xứng, thì $s$ bằng 1 và entropy cao quá 20,7 J/(mol K). Ở nhiệt độ phòng, đó là 6,2 kJ/mol trong $G$. Vậy hãy đọc dòng ấy. Việc này mất hai giây.

::: pitfall pit:ens-same-in-one-only (Hai chương trình, hai con số cho s)
Hãy lấy một phản ứng mà trong đó một cấu trúc được tìm thấy cùng với tính đối xứng của nó, còn cấu trúc kia thì không. Khi ấy hiệu của hai $G$ có một $R\ln s$ sai trong đó, và không có thông báo lỗi nào hiện ra. Hãy viết $s$ bên cạnh mỗi cấu trúc trong sổ của bạn, và tự tay đặt lại nó khi chương trình sai.
:::

## Những cái lò xo {#sec:ens-springs}

::: figure fig:ens-shake-from-a-wave {fig=q2-06-shake-from-a-wave width=1}
Entropy của một lò xo ở 298,15 K theo số sóng của nó. Trên 1000 cm⁻¹, một lò xo cho chưa đến 0,4 J/(mol K). Dưới 200 cm⁻¹, đường cong leo rất nhanh.
:::

Đường cong có một lời nhắn cho công việc của bạn. Phần lớn sóng của một phân tử nhỏ là cứng, và entropy của chúng gần bằng không. Bạn có thể dời một sóng từ 3000 đến 3100 cm⁻¹ mà entropy không đổi ở chữ số nào chúng tôi in ra. Vài sóng ở đầu bên trái mang toàn bộ entropy của dao động. Ta sẽ trở lại với chúng ở @sec:ens-soft.

::: figure fig:ens-heat-the-spring {fig=q2-06-heat-the-spring width=1 interactive=heat-the-spring}
Một lò xo có số sóng 200 cm⁻¹ ở 298,15 K. Bên trái: các mức của nó, cùng phần phân tử nằm ở mỗi mức. Bên phải: những gì lò xo thêm vào $E$: năng lượng điểm không, nhiệt, và $-TS$. Trong hình động, bạn thay đổi số sóng và nhiệt độ.
:::

@fig:ens-heat-the-spring có một điều bất ngờ. Một lò xo như thế thêm 1,20 kJ/mol năng lượng điểm không và 1,47 kJ/mol nhiệt, rồi lấy đi 2,66 kJ/mol qua entropy của nó. Cộng lại, chúng thành 0,01 kJ/mol. Gần 200 cm⁻¹, một lò xo không thêm gì vào $G$ ở nhiệt độ phòng. Lò xo cứng hơn nâng $G$ lên, lò xo mềm hơn hạ $G$ xuống.

::: figure fig:ens-sum-for-water {fig=q2-06-sum-for-water width=1}
Phép cộng cho hơi nước ở 298,15 K và 1 bar, từng dòng một, từ các hằng số và các dải đo được [@cccbdb2022].
:::

::: example ex:ens-water-gas (Hơi nước)
Nước có $M = \qty{18.015}{u}$, ba hằng số $27{,}877$, $14{,}512$ và $\qty{9.285}{cm^{-1}}$, $s = 2$, và các dải ở 3657, 1595 và 3756 cm⁻¹ [@cccbdb2022].

*Bay.* $12{,}472\times\ln 18{,}015 + 108{,}86 = \qty{144.91}{J/(mol K)}$.

*Quay.* Số trạng thái là
$$ \frac{\sqrt\pi}{2}\sqrt{\frac{\qty{207.22}{}^3}{\qty{27.877}{}\times\qty{14.512}{}\times\qty{9.285}{}}} = \qty{43.13}{}, $$
nên $S_\mathrm{turn} = \qty{8.3145}{J/(mol K)}\times(\ln 43{,}13 + 1{,}5) = \qty{43.77}{J/(mol K)}$.

*Dao động.* Chỉ dao động uốn là đáng kể. $x = 1595/207{,}22 = 7{,}697$ cho $\qty{0.03}{J/(mol K)}$.

*Tổng.* $144{,}91 + 43{,}77 + 0{,}03 = \qty{188.71}{J/(mol K)}$, hoặc 188,72 nếu giữ nhiều chữ số hơn. Bảng ghi 188,84 [@cox1989].

*Nhìn lại.* Ta thấp hơn 0,12 J/(mol K), tức là 0,04 kJ/mol trong $TS$. Với một nhà hoá học hỏi về một phản ứng, chừng ấy chẳng là gì.
:::

::: figure fig:ens-shares-of-entropy {fig=q2-06-shares-of-entropy width=1}
Ba phần của sáu chất khí, từ các hằng số và dải đo được [@cccbdb2022; @huberherzberg2026]. Phần bay là phần lớn nhất ở mỗi chất khí, và nó hầu như không đổi từ khí này sang khí khác. Hình dạng làm nên phần lớn sự khác nhau.
:::

## Spin và những dòng chữ nhỏ khác {#sec:ens-small-print}

Ba tổng này đếm các chuyển động của hạt nhân. Các electron cũng có thể thêm vào những cách khác. Một phân tử oxygen có hai electron cùng spin, và điều này cho ba trạng thái ở gần như cùng một năng lượng, nên thêm $R\ln3 = 9{,}13$ J/(mol K) (@sec:stp-oxygen-spin). Chương trình cộng phần này khi bạn đã cho nó đúng spin ở đầu vào.

Còn ba điều nữa nằm trong những dòng chữ nhỏ. Chất khí thì loãng, nên các phân tử không cảm thấy nhau. Phân tử quay như một vật cứng, và nó không dãn ra khi quay nhanh. Và nó có *một* hình dạng. Điều thứ ba là một lời hứa mà nhiều phân tử không giữ. @sec:ens-the-row nêu tên một phân tử như thế, và Chương 7 nói về chuyện này.

::: figure fig:ens-check-which-gas {fig=q2-06-check-which-gas width=1}
Bốn cột và bốn chất khí, dành cho câu hỏi thứ nhất.
:::

::: check chk:fly-turn-shake
1. @fig:ens-check-which-gas có entropy của bốn chất khí, chia thành từng phần. Cột nào thuộc về chất khí nào, và nhờ đâu mà bạn biết?
2. Một chương trình tìm thấy một cấu trúc của ammonia với $s = 1$. Entropy của nó sai bao nhiêu, và theo hướng nào?
3. Một sóng dời từ 1595 đến 1649 cm⁻¹. Entropy của nước thay đổi nhiều hơn hay ít hơn 0,05 J/(mol K)? Hãy trả lời mà không dùng máy tính.
:::
