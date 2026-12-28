---
title: Khi lạnh thì chất bẩn thắng
source: content/M2-solid-state-chemistry/09-empty-places/04-dirt-wins-when-it-is-cold.md
source_hash: 0f037fdb
translator: agent:vi-2026-12
reviewed_by: ""
---

Một tinh thể muối tinh khiết ở nhiệt độ phòng đáng lẽ có 3 chỗ trống của sodium trong $10^{17}$ chỗ. Bây giờ hãy lấy một hạt muối trên bàn ăn nhà bạn. Trong nó có bao nhiêu chỗ trống? Nhiều hơn thế rất xa, và không chỗ nào trong đó dính dáng gì đến nhiệt.

## Một ion dư một điện tích {#sec:vac-calcium}

Nước biển có chứa calcium, và một ít ở lại trong muối. Khi một ion calcium chiếm một chỗ trong tinh thể, nó nằm ở nơi đáng lẽ của một ion sodium. Nó có điện tích $+2$, mà chỗ ấy chỉ dành cho $+1$. Tinh thể không được phép thành dương. Vậy một ion sodium *thứ hai* phải đi, và chỗ của nó để trống (@fig:vac-calcium). Bạn đã gặp phương trình này ở @eq:vac-calcium.

::: figure fig:vac-calcium {fig=m2-09-calcium-brings-a-gap width=1}
Một ion calcium thay cho hai ion sodium, và chỉ một trong hai chỗ được lấp. Theo nghĩa của @eq:vac-charge, hai khuyết tật có điện tích ngược dấu.
:::

Chỗ trống này không phải là chuyện nhiệt độ. Nó có mặt vì calcium có mặt. Hãy làm nguội tinh thể, nó vẫn ở đó.

Vậy một tinh thể thật có hai nguồn chỗ trống. Nhiệt làm ra một số theo cặp, và mỗi ion lạ có hai điện tích mang thêm một chỗ. Gọi tỉ lệ của những ion này là $c$. Các điện tích trong tinh thể phải cộng lại bằng 0:
$$ [\mathrm{V_{Na}^{\prime}}] = c + [\mathrm{V_{Cl}^{\bullet}}] . $$ {#eq:vac-neutral}
Và tích của hai tỉ lệ vẫn là $K_\mathrm{S}$ (@eq:vac-product). Hai phương trình với hai ẩn cho
$$ [\mathrm{V_{Na}^{\prime}}] = \frac{c}{2} + \sqrt{\frac{c^2}{4} + K_\mathrm{S}} . $$ {#eq:vac-with-dirt}
Hãy nhìn hai đầu. Không có ion lạ thì đây là $\sqrt{K_\mathrm{S}}$, như trước. Nếu $K_\mathrm{S}$ rất nhỏ so với $c^2$ thì nó chỉ còn là $c$.

::: example ex:vac-calcium (Một ion calcium trong một triệu)
*Từ nhiệt độ nào trở lên thì riêng nhiệt làm ra được nhiều chỗ trống bằng một ion lạ trong một triệu chỗ?*

Ta cần $x_\mathrm{v} = 10^{-6}$ trong @eq:vac-share. Lấy logarit rồi giải ra nhiệt độ:
$$ T = \frac{\Delta H_\mathrm{S}}{\Delta S - 2R\ln x_\mathrm{v}} = \frac{\qty{2.12}{eV}}{(\qty{6.2}{} + \qty{27.6}{})\,k_\mathrm{B}} = \qty{727}{K} . $$
Không có entropy của các hàng xóm thì sẽ là 890 K.

Dưới 727 K các ion lạ thắng, còn trên đó thì nhiệt thắng. Với 10 ion lạ trong một triệu chỗ, ranh giới ở 842 K, và với 100 ion thì ở 999 K.

*Nhìn lại.* Một phần triệu là độ tinh khiết 99,9999 phần trăm. Ngay cả một loại muối như thế, khi nóng 400 °C, vẫn có chỗ trống là do chất bẩn.
:::

Còn muối trên bàn ăn nhà bạn thì sao? Một nhóm ở Ý đo các chất khoáng trong muối ăn, và trong phần lớn các mẫu của mình họ tìm thấy từ 1,9 đến 3,8 g calcium trong một kilôgam. Họ dẫn những nghiên cứu khác, có nơi chỉ 0,09 g [@disalvo2023]. Nếu tất cả số này nằm trong tinh thể thì từ 130 đến 5500 chỗ trong một triệu sẽ có ion calcium. Thật ra một phần lớn của nó nằm cạnh các tinh thể, thành những muối riêng. Nhưng chỉ một phần trăm của giá trị nhỏ nhất đã nhiều gấp năm mươi tỉ lần con số 3 trong $10^{17}$ của nhiệt. Ở nhiệt độ phòng, chất bẩn luôn thắng.

Loại chỗ kia cũng nhận ra điều đó. Ở 800 K, trong một triệu chỗ mỗi loại, một tinh thể tinh khiết có 4,7 chỗ trống. Với 10 ion lạ trong một triệu chỗ thì theo @eq:vac-with-dirt có 11,8 chỗ trống của sodium. Tích không được đổi, nên chỉ còn 1,8 cho chloride. Với tích số tan, đây là hiệu ứng của ion chung. Ở đây "ion chung" là một chỗ trống.

## Hai độ dốc trong một đường {#sec:vac-two-slopes}

Làm sao *thấy* được điều này? Không phải bằng cách đếm. Nhưng với các hàng xóm, một chỗ trống là một cánh cửa. Một ion sodium cạnh nó có thể nhảy vào, và khi ấy chỗ của chính ion ấy thành trống. Có một điện trường dọc theo tinh thể thì những cú nhảy theo một hướng thắng thế, và một dòng điện chạy. Chương 11 bàn trọn chuyện này. Ở đây bạn chỉ cần một điều: độ dẫn điện là tỉ lệ chỗ trống nhân với cơ may của một cú nhảy, và cơ may ấy chứa một thừa số Boltzmann $\mathrm{e}^{-E_\text{nhảy}/k_\mathrm{B}T}$ với 0,80 eV [@dreyfus1962].

::: example ex:vac-slopes (Một đường, hai năng lượng)
*Vẽ logarit của độ dẫn điện theo $1/T$. Các độ dốc ứng với những năng lượng nào?*

*Khi lạnh*, các ion lạ định sẵn số chỗ trống. Chỉ cú nhảy là tuỳ vào nhiệt độ. Độ dốc ứng với 0,80 eV.

*Khi nóng*, tinh thể tự làm ra chỗ trống, và mỗi chỗ tốn một nửa cái giá của một cặp: $2{,}12/2 = \qty{1.06}{eV}$. Ngoài ra mỗi cú nhảy tốn 0,80 eV. Hai hàm mũ nhân với nhau thì các số mũ cộng lại. Độ dốc ứng với $1{,}06 + 0{,}80 = \qty{1.86}{eV}$.

*Nhìn lại.* Vậy một đường cho cả hai con số. Phần lạnh cho cú nhảy, và hiệu của hai độ dốc là một nửa của một cặp.
:::

::: figure fig:vac-two-slopes {fig=m2-09-two-slopes width=1 interactive=two-slopes}
Độ dẫn điện của muối trong mô hình, nhân với $T$ (Chương 11 nói vì sao). Nét đứt: một tinh thể tinh khiết. Trong hình động, bạn chọn số ion lạ, và chỗ gãy dịch đi.
:::

Người ta tìm ra những con số như vậy bằng cách này. Năm 1950, hai nhà vật lí đo muối có và không có ion lạ. Với tinh thể "tinh khiết" của mình, họ tính ra $1{,}0 \times 10^{17}$ chỗ trống trong một xentimét khối, và dưới 550 °C con số ấy không đổi [@etzel1950]. Một xentimét khối muối có $2{,}2 \times 10^{22}$ chỗ cho sodium. Vậy tinh thể của họ có 4,5 ion lạ trong một triệu chỗ, và nó không tinh khiết như tên gọi. Bây giờ hãy thử các con số của chúng ta. Với 4,5 phần triệu, chỗ gãy phải nằm ở 798 K, tức 525 °C. Hai nhà vật lí thấy nó ở 550 °C.

Những đường thật còn có thêm chỗ gãy. Khi lạnh, một ion calcium và một chỗ trống hút nhau, vì một bên được tính là cộng và bên kia là trừ. Chúng ngồi cạnh nhau, và một cặp như thế không chở dòng điện. Lạnh hơn nữa thì các ion lạ rời tinh thể và xây những hạt nhỏ của riêng chúng [@dreyfus1962b]. Mô hình hai độ dốc của chúng ta không biết gì về chuyện này.

## Một cái cân cho biết đó là khuyết tật nào {#sec:vac-density}

Từ Mục 9.2 còn một điều bỏ ngỏ. Ba phép cân bằng cho phép hai phương trình với calcium chloride trong muối. Ở phương trình này, một chỗ của sodium để trống. Ở phương trình kia, ion chloride thứ hai chen vào giữa các chỗ. Phương trình nào đúng?

Hãy cân. Trong trường hợp thứ nhất, một ion calcium nặng đến và *hai* ion sodium đi. Trong trường hợp thứ hai, ngoài mọi thứ còn thêm một ion chloride. Các ô mạng gần như nhau, nhưng khối lượng của chúng thì không.

::: example ex:vac-density (Một phần trăm calcium)
*Cứ 100 chỗ của sodium thì một chỗ có ion calcium. Với mỗi khuyết tật, khối lượng riêng là bao nhiêu?* Ô mạng là ô của muối tinh khiết, 564,01 pm, có bốn đơn vị công thức (Chương 1).

*Chỗ trống.* Với mỗi đơn vị công thức có 0,98 Na, 0,01 Ca và 1 Cl. Đó là $0{,}98 \times 22{,}99 + 0{,}01 \times 40{,}08 + 35{,}45 = \qty{58.38}{g/mol}$.

*Chloride xen giữa các chỗ.* Bây giờ là 0,99 Na, 0,01 Ca và 1,01 Cl, và $\qty{58.97}{g/mol}$.

*Khối lượng riêng.* Muối tinh khiết với 58,44 g/mol có 2,164 g/cm³. Trong cùng một ô mạng, khối lượng riêng đi theo khối lượng:
$$ \qty{2.164}{} \times \frac{\qty{58.38}{}}{\qty{58.44}{}} = \qty{2.161}{g/cm^3}, \qquad \qty{2.164}{} \times \frac{\qty{58.97}{}}{\qty{58.44}{}} = \qty{2.183}{g/cm^3} . $$

*Nhìn lại.* Khối lượng riêng thứ hai lớn hơn một phần trăm, và một cái cân tốt thấy ngay điều đó. Khối lượng riêng thứ nhất nhỏ hơn một phần nghìn. Một khác biệt nhỏ như thế cũng có thể đến từ ô mạng, vì ô mạng thay đổi một chút khi có calcium. Vì vậy người ta đo thêm cả cạnh bằng tia X.
:::

::: figure fig:vac-density {fig=m2-09-density-tells width=1}
Khối lượng riêng của muối có calcium, tính cho hai khuyết tật.
:::

Trong muối, đó là chỗ trống. Độ dẫn điện cũng nói vậy, vì nó đếm được một chỗ trống cho mỗi ion lạ [@dreyfus1962b]. Giữa các ion của muối có ít khoảng không, và ion chloride thì lớn. Trong calcium fluoride, hình mẫu có những căn phòng trống, và ở đó chính ion âm bước sang một bên [@jacobs1976]. Với các ion lạ có điện tích ba, bạn nên dự đoán rằng trong một tinh thể như thế sẽ là khuyết tật kia. Nhưng dự đoán thì chưa đủ, nên người ta đem cân.

::: figure fig:vac-check-density {fig=m2-09-check-which-defect width=0.75}
Potassium chloride (kali clorua) có calcium. Các đường được tính ra, còn điểm thì bịa ra cho trang này.
:::

::: check chk:vac-which-defect
1. Đường A trong @fig:vac-check-density ứng với khuyết tật nào, và đường B ứng với khuyết tật nào?
2. Điểm ấy nói gì?
3. Vì sao ở đây hai đường tách ra đều hai phía hơn so với @fig:vac-density? Hãy so khối lượng của các ion.
4. Có người có một tinh thể muối với chỗ gãy ở 727 K. Nó có khoảng bao nhiêu ion lạ có hai điện tích?
:::
