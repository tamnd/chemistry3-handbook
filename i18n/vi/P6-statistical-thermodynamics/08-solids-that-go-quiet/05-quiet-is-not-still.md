---
title: Lặng không phải là đứng yên
source: content/P6-statistical-thermodynamics/08-solids-that-go-quiet/05-quiet-is-not-still.md
source_hash: 03bba847
translator: agent:vi-2026-12
reviewed_by: ""
---

Ở 0 K, mọi cái thang của tinh thể đều ở mức thấp nhất. Không lấy thêm nhiệt ra được nữa. Vậy tinh thể có đứng yên không?

## Còn lại nửa bậc {#sec:qui-half-step}

Các mức của một lò xo không nằm ở 0, 1, 2 bậc trên đáy thung lũng. Chúng nằm ở $\tfrac12$, $\tfrac32$, $\tfrac52$ bậc (@law:vib-ladder). Trong chương này ta đã đếm từ *mức* thấp nhất, nên nửa bậc ấy bị giấu đi (@fig:qui-lowest-step). Đó là năng lượng điểm không (@def:vib-zero-point-energy).

::: figure fig:qui-lowest-step {fig=p6-08-lowest-step-has-energy width=1}
Một lò xo của tinh thể ở 0 K. Nó đứng ở mức thấp nhất, nửa bậc trên đáy thung lũng. Đường cong vẽ trên mức cho biết có thể tìm thấy nguyên tử ở đâu.
:::

::: example ex:qui-zero-point (Trong kim cương còn lại bao nhiêu?)
Mỗi nốt giữ lại $\tfrac12h\nu$. Tần số trung bình của tất cả các nốt trong phép đếm là $\tfrac34\nu_\mathrm{D}$, vì phần lớn các nốt nằm gần mép trên. Một mol nguyên tử có $3N_\mathrm{A}$ nốt, nên
$$ E_0 = 3N_\mathrm{A}\times\tfrac12\times\tfrac34\,h\nu_\mathrm{D} = \tfrac98R\theta_\mathrm{D}. $$ {#eq:qui-zero-point}
Với kim cương, đó là $\tfrac98\times\qty{8.314}{J/(mol.K)}\times\qty{1860}{K} = \qty{17.4}{kJ/mol}$. Với đồng là 3,2 kJ/mol, và với chì là 0,6.

*Nhìn lại.* Trên suốt con đường từ 0 đến 298 K, một mol kim cương chỉ nhận chừng 0,5 kJ nhiệt. Vậy viên kim cương trên tay bạn có năng lượng ở các mức thấp nhất nhiều gấp ba mươi lần trong tất cả hơi ấm của nó. Và không ai lấy phần ấy ra được.
:::

Vậy một con số không ai lấy ra được thì có ích gì? Người ta *nhìn thấy* nó, ở ít nhất ba nơi.

**Trong một cân bằng.** Nơi thứ nhất bạn đã gặp ở Chương 7. Khi lạnh, chất khí có ít HD hơn các tấm thẻ nói, vì ba phân tử có ba cái sàn khác nhau (@sec:keq-floors).

**Trong kích thước của một tinh thể.** Carbon có một đồng vị nặng, $\ce{^13C}$. Các electron của nó vẫn thế, nên thung lũng vẫn thế. Nhưng nguyên tử nặng hơn có nửa bậc thấp hơn. Thung lũng ấy không cân: nó dốc về phía nguyên tử bên cạnh và thoải về phía kia. Nguyên tử đứng cao hơn trong thung lũng thì trung bình ở xa ra ngoài hơn một chút. Vậy kim cương làm bằng carbon nhẹ phải *lớn* hơn một chút. Đúng là như thế. Cạnh ô mạng của nó dài hơn 15 phần trong 100 000 [@holloway1991] (@fig:qui-isotopes).

::: figure fig:qui-isotopes {fig=p6-08-isotopes-in-a-crystal width=1}
Cùng một thung lũng với một nguyên tử nhẹ và một nguyên tử nặng. Nguyên tử nhẹ đứng cao hơn, và chỗ trung bình của nó ở xa ra ngoài hơn. Hai tinh thể được vẽ với chỗ khác nhau phóng to 300 lần.
:::

**Trong một chất lỏng không bao giờ đông.** Helium (heli) sôi ở 4,2 K. Hãy làm lạnh nó đến đâu tuỳ bạn: ở 1 bar, nó vẫn lỏng, xuống tận 0 K. Chỉ dưới áp suất chừng 25 bar nó mới thành tinh thể [@wikipediahelium2026]. Nguyên tử của nó nhẹ, nên nửa bậc của chúng cao. Và chúng hút nhau rất yếu, nên thung lũng nông. Chuyển động còn lại quá lớn so với một chỗ trong tinh thể (@fig:qui-helium).

::: figure fig:qui-helium {fig=p6-08-helium-stays-liquid width=1}
Hai thung lũng ở 0 K. Trái: argon (agon), có mức thấp nhất nằm gần đáy. Phải: helium, có thung lũng nông và một mức nằm cao trong đó. Các độ cao chỉ là phác hoạ, không theo tỉ lệ.
:::

## Cái gì dừng lại, cái gì không {#sec:qui-what-stops}

Vậy "lặng" nghĩa là gì? *Sự lựa chọn* dừng lại. Ở nhiệt độ phòng, tinh thể có nhiều cách chia các gói của nó. Ở 0 K, mọi cái thang đều ở mức thấp nhất. Chỉ có một cách, và entropy của dao động là $k\ln1 = 0$. Đó là định luật thứ ba của P3 (@law:low-third-law), nhìn từ bên trong. Với dao động, bây giờ ta biết *vì sao* nó đúng: một cái thang có một mức thấp nhất, và gần 0 K thì không còn gì khác mở cửa.

::: figure fig:qui-what-stops {fig=p6-08-what-stops-at-zero width=1}
Khi làm lạnh một tinh thể xuống 0 K: cái gì lặng đi, và cái gì ở lại.
:::

@fig:qui-what-stops xếp các phần ra hai bên. Trạng thái thấp nhất không phải là một khung hình dừng. Đó là một trạng thái có độ rộng về chỗ đứng và về tốc độ, và nó không thay đổi theo thời gian. Vậy không có gì để nhìn thấy kiểu như một quả cầu nhỏ chạy đi chạy lại. Đó là một ý nghĩ khó, và bạn không cần thích nó ngay. Các con số của HD, của ô mạng kim cương và của helium thì không bận tâm.

Còn một điều bất ngờ nữa. Định luật thứ ba nói rằng entropy đi đến một giá trị cố định. Giá trị ấy có luôn bằng không? Trong vài tinh thể, mỗi phân tử có một lựa chọn chẳng tốn gì, và lựa chọn ấy vẫn mở cho đến những nhiệt độ thấp nhất. Chương 9 sẽ đếm chúng.
