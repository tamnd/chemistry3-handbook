---
title: Răng nào dài nhất?
source: content/P5-molecular-spectroscopy/03-the-spinning-stick/02-which-tooth-is-longest.md
source_hash: 54ed5d1e
translator: agent:vi-2026-12
reviewed_by: ""
---

Các răng của một chiếc lược cách đều nhau. Nhưng chúng không dài bằng nhau. Một vạch mạnh đến đâu là tuỳ có bao nhiêu phân tử đứng sẵn cho nó. Vì vậy độ dài của các răng cho bạn biết một điều mới: chất khí ấm đến mức nào.

## Nhiều hướng, ít phân tử {#sec:rgd-two-factors}

Một phân tử có $J$ = 0 thì có một trạng thái. Với $J$ = 1 là ba, với $J$ = 2 là năm, và nói chung là $2J + 1$ (@fig:rgd-many-directions). Thiên nhiên không ưu ái trạng thái nào. Vì vậy một mức cao hơn thì rộng chỗ hơn, và điều này kéo các phân tử lên.

::: figure fig:rgd-many-directions {fig=p5-03-many-directions width=1}
Mỗi mức có mấy trạng thái? Mũi tên là moment động lượng, và mỗi mũi tên trong một nhóm là một trạng thái. Mọi mũi tên của một nhóm có cùng năng lượng. Hình vẽ phỏng.
:::

Phía bên kia là năng lượng. Một trạng thái nằm cao hơn một lượng $E$ thì chứa ít phân tử hơn theo thừa số $\mathrm{e}^{-E/kT}$. Hai điều ấy gộp lại cho đám đông ở mức $J$:
$$ N_J \propto (2J+1)\,\mathrm{e}^{-hc\tilde B J(J+1)/kT}. $$ {#eq:rgd-crowd}
Thừa số thứ nhất tăng chậm và tăng mãi. Thừa số thứ hai giảm, lúc đầu chậm rồi sau đó dốc hẳn. Tích của chúng là một ngọn đồi (@fig:rgd-two-factors).

::: figure fig:rgd-two-factors {fig=p5-03-two-factors-one-hill width=1}
Nhiều hướng hơn, mỗi hướng ít phân tử hơn, và một ngọn đồi. Ba đường cong là của carbon monoxide ở 100 K và được tính ra. Đỉnh đồi nằm ở $J$ = 4.
:::

::: example ex:rgd-crowd-of-co (Đám đông của carbon monoxide)
Ở 100 K, bao nhiêu phần của số phân tử nằm ở $J$ = 3, 4 và 5?

Trước hết là ước đoán. Có phải mức thấp nhất là mức đông nhất không?

Phép tính. Chia $hc\tilde B$ cho $k$, bạn được một nhiệt độ: 2,766 K. Vậy thừa số năng lượng là $\mathrm{e}^{-2{,}766\,J(J+1)/100}$.
$$ J=3:\ 7 \times \qty{0.7175}{} = \qty{5.02}{}, \qquad J=4:\ 9 \times \qty{0.5751}{} = \qty{5.18}{}, \qquad J=5:\ 11 \times \qty{0.4361}{} = \qty{4.80}{} . $$
Tổng của những con số này trên *mọi* mức là 36,5. Vậy các phần là 13,8; 14,2 và 13,1 phần trăm.

*Điều này nghĩa là:* đỉnh nằm ở $J$ = 4, và nó bằng phẳng. Mức thấp nhất chỉ chứa $1/36{,}5$, tức 2,7 phần trăm. Ở 298 K, đỉnh nằm ở $J$ = 7 với 8,3 phần trăm (@ex:vib-most-frequent-turn). Trong một đám mây 10 K, đỉnh nằm ở $J$ = 1 với 43 phần trăm.
:::

Con số 36,5 đáng được nhìn lại lần nữa. Đó là tổng theo các trạng thái, và nó nói các phân tử dùng đến bao nhiêu trạng thái. Với một cây gậy, bạn viết ra được nó ngay.

::: example ex:rgd-count-of-states (Có bao nhiêu trạng thái đáng kể?)
Ở 298 K, carbon monoxide dùng đến bao nhiêu trạng thái quay?

Phép tính. Nếu các mức nằm sát nhau, tổng theo $J$ trở thành một diện tích. Với $x = J(J+1)$, tổng ấy là
$$ \sum_J (2J+1)\,\mathrm{e}^{-\theta J(J+1)/T} \approx \int_0^\infty \mathrm{e}^{-\theta x/T}\,\mathrm{d}x = \frac{T}{\theta}, \qquad \theta = \frac{hc\tilde B}{k} = \qty{2.766}{}\ \mathrm{K}. $$
Ở 298 K, con số này là 107,7. Cộng từng số hạng một thì được 108,1.

*Điều này nghĩa là:* năng lượng nhiệt $kT$ đủ cho chừng 108 trạng thái dùng. Ở 10 K, công thức ngắn cho 3,6 còn tổng đúng là 4,0. Khi chỉ có vài mức đáng kể thì diện tích là một hình ảnh tồi.
:::

Bạn có thể xem ngọn đồi di chuyển ở @fig:rgd-hill-of-co. Chất khí ấm hơn có ngọn đồi rộng hơn và thấp hơn, và đỉnh đồi dời lên $J$ cao hơn. Nó dời chậm: nhiệt độ gấp bốn lần thì $J$ chỉ khoảng gấp đôi.

::: figure fig:rgd-hill-of-co {fig=p5-03-hill-of-co width=1 interactive=hill-of-co}
Đám đông của carbon monoxide ở 10, 20, 100, 298 và 1000 K. Các con số được tính bằng @eq:rgd-crowd, và các điểm của mỗi ngọn đồi cộng lại thành 100 phần trăm.
:::

## Răng dài nhất không ở chỗ đông nhất {#sec:rgd-longest-tooth}

Bây giờ là một cái bẫy. Mức đông nhất ở 298 K là $J$ = 7. Vậy vạch mạnh nhất xuất phát từ $J$ = 7. Có đúng không?

Không đúng. Vạch vô tuyến mạnh nhất của carbon monoxide ấm xuất phát từ $J$ = 12. Có ba thứ quyết định một vạch lấy đi bao nhiêu ánh sáng, và đám đông chỉ là thứ đầu tiên.

::: derivation der:rgd-strongest (Từ đám đông đến răng dài nhất)
*Đám đông.* Mức $J$ chứa một phần tỉ lệ với $(2J+1)\,\mathrm{e}^{-\theta J(J+1)/T}$.

*Độ mạnh của một phân tử.* Với bậc từ $J$ lên $J+1$, bình phương của moment lưỡng cực chuyển mức, cộng theo mọi hướng, là $\mu^2(J+1)/(2J+1)$ cho mỗi phân tử. Thừa số $2J+1$ triệt tiêu với thừa số của đám đông. Photon có tần số cao hơn thì dễ bị nhận hơn, tỉ lệ với $\nu$, và $\nu$ tỉ lệ với $J+1$. Đến đây chúng ta có hai thừa số $J+1$.

*Cái được trả lại.* Ánh sáng cũng đẩy các phân tử từ $J+1$ xuống $J$, và mỗi phân tử như thế trả lại một photon. Chỉ phần dư của trạng thái dưới mới đáng kể: $1 - \mathrm{e}^{-h\nu/kT}$. Photon vô tuyến thì nhỏ so với $kT$, nên hai trạng thái đông gần bằng nhau. Phần dư chỉ khoảng $h\nu/kT$, và đó là thừa số $J+1$ thứ ba.

Gộp lại, một vạch có độ mạnh
$$ S_J \propto (J+1)^3\,\mathrm{e}^{-\theta J(J+1)/T} \qquad (h\nu \ll kT). $$ {#eq:rgd-strength}
Đỉnh của đám đông nằm ở chỗ độ dốc của $(2J+1)\,\mathrm{e}^{-\theta J(J+1)/T}$ bằng 0. Điều này cho $2J+1 = \sqrt{2T/\theta}$, tức là
$$ J_\text{đám đông} = \sqrt{\frac{T}{2\theta}} - \frac12 . $$ {#eq:rgd-top-of-crowd}
Đỉnh của @eq:rgd-strength nằm gần
$$ J_\text{vạch} + 1 \approx \sqrt{\frac{3T}{2\theta}} . $$ {#eq:rgd-top-of-line}
Nó nằm xa hơn khoảng $\sqrt3$ lần.
:::

Với 298 K, hai công thức cho 6,8 và 11,7, vậy đám đông nằm ở 7 còn răng dài nhất xuất phát từ 12. Ở 100 K, đám đông nằm ở 4 còn răng dài nhất xuất phát từ 6. Ở 20 K, hai con số là 1 và 2.

Điều này đúng cho những vạch *lấy* ánh sáng, khi nhìn trên nền một ngọn đèn ấm. Một kính thiên văn nghe một đám mây lạnh phát sáng thì gặp những thừa số khác, nhưng ý vẫn thế: đám đông, độ mạnh của một phân tử, và đường quay về.

::: figure fig:rgd-heights {fig=p5-03-heights-of-the-teeth width=1}
Chiếc lược của carbon monoxide ở 20 K và ở 298 K. Các răng đứng ở cùng những chỗ, chỉ có độ dài của chúng thay đổi. Dấu nhọn chỉ vạch xuất phát từ mức đông nhất. Tính với phần dư đầy đủ, và trong mỗi chiếc lược, răng dài nhất có độ dài 1.
:::

## Một nhiệt kế không ai chạm vào {#sec:rgd-thermometer}

Vậy chỗ đứng của các răng nói *cái gì* đang quay, còn độ dài của chúng nói nó *ấm đến đâu*. Hai cái răng là đủ. Hãy lấy tỉ số của chúng, và mọi thứ thuộc về lượng khí đều biến mất. Cái còn lại là $T$. Nhờ vậy mà người ta biết nhiệt độ của một đám mây không ai đến được.

Có hai cái bẫy. Nếu một vạch mạnh đến mức chất khí không cho gì đi qua ở chỗ của nó, cái răng không dài ra được nữa, và tỉ số nói sai. Và chất khí phải kịp chia đều năng lượng giữa các phân tử qua những lần va chạm. Trong những đám mây loãng nhất, việc này lâu đến nỗi chuyển động quay lạnh hơn chuyển động bay.

::: check chk:rgd-colder-or-warmer
@fig:rgd-check-temperature cho thấy hai chiếc lược của cùng một chất khí, carbon monoxide.

1. Chiếc lược nào là của chất khí lạnh hơn?
2. Răng dài nhất của chiếc lược A xuất phát từ $J$ nào? Răng đầu tiên xuất phát từ $J$ = 0.
3. Các răng của chất khí ấm hơn có đứng ở những chỗ khác không?
4. Một chất khí khác có $\tilde B$ nhỏ bằng một phần tư. Ở cùng nhiệt độ, răng dài nhất của nó xuất phát từ $J$ nhỏ hơn hay lớn hơn?
:::

::: figure fig:rgd-check-temperature {fig=p5-03-check-colder-or-warmer width=1}
Cho @chk:rgd-colder-or-warmer. Hai chiếc lược của carbon monoxide ở hai nhiệt độ, tính ra. Trong mỗi chiếc lược, răng dài nhất có độ dài 1.
:::
