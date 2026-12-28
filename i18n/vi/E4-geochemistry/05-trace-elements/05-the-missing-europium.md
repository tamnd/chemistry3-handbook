---
title: Phần europium bị thiếu
source: content/E4-geochemistry/05-trace-elements/05-the-missing-europium.md
source_hash: 18a3dfcd
translator: agent:vi-2026-12
reviewed_by: ""
---

Lớp vỏ thiếu một người anh em. Biểu đồ của nó đi xuống trơn tru, samarium 38, gadolinium 26, và ở giữa europium đáng lẽ có khoảng 31. Nó có 20. Phần còn lại ở đâu?

## Một người anh em với hai điện tích {#sec:ppm-two-charges}

Europium giữ được nhiều hơn các anh em một electron. Khi ấy nó là $\ce{Eu^2+}$ chứ không phải $\ce{Eu^3+}$. Đó là hai vị khách khác hẳn nhau. Với tám láng giềng, $\ce{Eu^3+}$ có bán kính 106,6 pm và ngồi đúng hàng giữa các anh em. $\ce{Eu^2+}$ có 125 pm. Con số ấy gần bằng $\ce{Sr^2+}$ với 126 pm, và điện tích thì như nhau.

::: figure fig:ppm-europium-two-charges {fig=e4-05-europium-has-two-charges width=1}
Năm ion, vẽ cùng một tỉ lệ. Europium mang hai điện tích trông giống strontium, còn mang ba điện tích thì giống samarium và gadolinium. Bán kính với tám láng giềng, dữ liệu theo [@shannonpymatgen2023].
:::

Bạn đã biết khoáng vật nào nhận strontium. Plagioclase có những chỗ dành cho calcium, và strontium ngồi vào đó rất vừa: $D = 1{,}83$. Vậy plagioclase cũng nhận $\ce{Eu^2+}$, còn các anh em mang ba điện tích thì đứng ngoài. Trong bảng ở @sec:ppm-one-mineral bạn thấy ngay điều đó. Samarium có 0,067, gadolinium 0,063, và ở giữa, europium có 0,34, gấp năm lần. Con số này thấp hơn 1,83 nhiều, vì trong phần lớn các khối nóng chảy chỉ một phần europium mang hai điện tích. Phần ấy lớn đến đâu là tuỳ hoạt áp của oxygen (@def:rbd-oxygen-fugacity). Ở đâu ít oxygen, ở đó có nhiều $\ce{Eu^2+}$ hơn.

Hãy nhìn các khoáng vật khác trong cùng bảng. Trong olivine, orthopyroxene và diopside, europium cư xử như các láng giềng của nó. Trong những khoáng vật phổ biến của basalt, chỉ plagioclase khác hẳn ở điểm này.

## Vết lõm sâu bao nhiêu? {#sec:ppm-notch}

Ta cần một con số cho chữ "thiếu". Hãy so europium đo được với giá trị mà một đường trơn sẽ có. Trên trục luỹ thừa của mười, điểm chính giữa hai điểm là căn bậc hai của tích hai giá trị.

::: definition def:ppm-europium-anomaly (Dị thường europium) {concept=europium-anomaly lean="none: một định nghĩa, không có gì để chứng minh"}
**Dị thường europium** là tỉ số giữa europium và giá trị nằm giữa hai láng giềng của nó, tất cả đã chia cho chondrite:
$$ \mathrm{Eu/Eu^{*}} = \frac{\mathrm{Eu}_\mathrm{N}}{\sqrt{\mathrm{Sm}_\mathrm{N}\,\mathrm{Gd}_\mathrm{N}}} . $$ {#eq:ppm-anomaly}
Dưới 1, biểu đồ có một vết lõm. Trên 1, nó có một cái gò. Dấu sao chỉ giá trị mà europium *đáng lẽ* có nếu không mang điện tích thứ hai của mình.
:::

Với lớp vỏ, nó bằng $20{,}0/\sqrt{38{,}5\times25{,}6} = 0{,}64$. Thiếu mất một phần ba lượng europium đáng lẽ phải có. Với hai mẩu basalt của ta, nó gần bằng 1, vậy không có vết lõm.

Cái gì khoét ra vết lõm? Không phải sự nóng chảy của đá manti, vì trong đá ấy không có plagioclase. Phải là một khối nóng chảy đang nguội. Tinh thể plagioclase lớn lên, nhận europium, chìm xuống hoặc nổi lên, và bỏ khối nóng chảy lại phía sau. Đó là công thức nóng chảy đi theo chiều ngược. Mỗi tinh thể mới nhận gấp $D$ lần những gì khối nóng chảy có vào lúc ấy. Khối nóng chảy còn lại có
$$ \frac{C}{C_0} = F^{\,D-1} , $$ {#eq:ppm-crystals}
trong đó $F$ bây giờ là phần của khối nóng chảy *vẫn còn lỏng*. Với $D = 0$, kết quả là $1/F$: nguyên tố vết dồn vào một lượng chất lỏng ngày càng ít. Với $D = 1$, không có gì thay đổi.

::: example ex:ppm-notch (Một nửa khối nóng chảy thành plagioclase)
*Câu hỏi.* Một khối nóng chảy có biểu đồ phẳng: Sm, Eu và Gd đều bằng 1. Một nửa của nó kết tinh, và chỉ có plagioclase tạo thành rồi rời đi. Vết lõm trong khối nóng chảy sâu bao nhiêu?

*Tính.* Với $F = 0{,}5$ và $D$ bằng 0,067; 0,34 và 0,063:
$$ \mathrm{Sm}: \qty{0.5}{}^{\qty{-0.933}{}} = \qty{1.91}{} , \qquad \mathrm{Eu}: \qty{0.5}{}^{\qty{-0.66}{}} = \qty{1.58}{} , \qquad \mathrm{Gd}: \qty{0.5}{}^{\qty{-0.937}{}} = \qty{1.91}{} . $$
$$ \mathrm{Eu/Eu^{*}} = \frac{\qty{1.58}{}}{\qty{1.91}{}} = \qty{0.83}{} . $$

*Kiểm tra.* Những tinh thể đã rời đi phải có đúng phần còn thiếu. Đó là một nửa khối lượng, với $2-1{,}91 = 0{,}09$ samarium và $2-1{,}58 = 0{,}42$ europium. Tỉ số của riêng chúng là 4,8, một cái gò cao. Vết lõm và cái gò gộp lại cho đường phẳng ban đầu.

*Điều này có nghĩa gì?* Trong khối nóng chảy, europium vẫn *nhiều* hơn trước. Nó chỉ tăng ít hơn các anh em. Vết lõm luôn là một phép so sánh.
:::

::: figure fig:ppm-notch-and-twin {fig=e4-05-a-notch-and-its-twin width=1}
Một biểu đồ phẳng tách làm hai. Khối nóng chảy có một vết lõm nhỏ, còn plagioclase đã rời đi có một cái gò cao. Mô hình với một nửa khối nóng chảy đã kết tinh, tính bằng @eq:ppm-crystals.
:::

Muốn đi từ 1 xuống 0,64 theo cách này, bốn phần năm khối nóng chảy phải thành plagioclase, và không thành gì khác. Khó mà tin điều đó cho cả lớp vỏ. Nếu có nhiều $\ce{Eu^2+}$ hơn thì hệ số lớn hơn, và ít tinh thể hơn cũng đủ. Cũng có thể plagioclase chưa bao giờ rời khỏi nơi xuất phát: khi một loại đá *có* plagioclase nóng chảy, feldspar giữ europium lại, và khối nóng chảy mang vết lõm từ lúc mới sinh. Trong cả hai trường hợp, phần europium bị thiếu phải nằm trong feldspar ở đâu đó bên dưới. Vết lõm nói *rằng* feldspar đã bị giữ lại, nhưng không nói ở đâu.

## Cái gò trên Mặt Trăng {#sec:ppm-hill-on-the-moon}

Nhìn bằng mắt thường, Mặt Trăng có hai màu, những vùng cao sáng và những đồng bằng tối. Các phi hành gia đã mang về đá của cả hai vùng.

::: figure fig:ppm-two-moon-rocks {fig=e4-05-two-moon-rocks width=1}
Hai loại đá của Mặt Trăng. Basalt sẫm màu của Apollo 11 có vết lõm sâu, còn mẫu anorthosite sáng màu 15415 có một cái gò cao gấp chừng năm mươi lần các láng giềng. Dữ liệu được tập hợp trong [@anderson1972; @lodders2025].
:::

Hòn đá sáng màu 15415 là một *anorthosite*, loại đá gần như toàn plagioclase. Nó nghèo mọi nguyên tố đất hiếm, chỉ khoảng một nửa chondrite hoặc ít hơn. Nhưng europium có 13,5, và $\mathrm{Eu/Eu^{*}}$ vào khoảng 49. Basalt sẫm màu của Apollo 11 có gấp 70 đến 100 lần chondrite, còn europium có 33. Dị thường của nó bằng 0,35. Chỗ này một cái gò, chỗ kia một vết lõm: hai thứ khớp nhau như hai mảnh của một tờ giấy bị xé.

::: figure fig:ppm-an-ocean-of-melt {fig=e4-05-an-ocean-of-melt width=1}
Câu chuyện trong ba bước, dưới dạng mô hình. Một lớp đá nóng chảy sâu nguội dần. Các tinh thể sẫm màu chìm xuống, còn plagioclase nhẹ hơn nên nổi lên. Về sau lớp sẫm màu lại nóng chảy và cho ra những thứ basalt có vết lõm. Hình vẽ minh hoạ, không theo tỉ lệ.
:::

Câu chuyện mà phần lớn mọi người kể là thế này. Thuở còn trẻ, Mặt Trăng được phủ bởi một đại dương đá nóng chảy. Olivine và pyroxene lớn lên trước và chìm xuống. Khi khoảng bốn phần năm đã đông đặc, plagioclase mới lớn lên. Nó nhẹ hơn khối nóng chảy như thế, nên nổi lên và dựng nên lớp vỏ sáng. Nó mang europium theo. Những gì chìm xuống từ phần nóng chảy còn lại thì mang vết lõm, và khi chúng nóng chảy lần nữa, rất lâu về sau, basalt sinh ra đã có vết lõm từ đầu [@wikipedialunarmagmaocean2026]. Người ta đã kể câu chuyện này từ năm 1970, chẳng bao lâu sau khi những hòn đá đầu tiên về đến nơi.

Nó đã được chứng minh chưa? Hai dị thường ấy thường được nêu làm bằng chứng cho đại dương nọ, và quả thật chúng nói rằng nhiều plagioclase đã tách khỏi nhiều đá nóng chảy [@rapp2015]. Chúng không nói rằng chuyện đó xảy ra trong *một* đại dương. Nhiều khối nóng chảy nhỏ hơn, khối này sau khối kia, cũng để lại đúng hai dấu hiệu ấy, và có người bảo vệ cách giải thích này. Thêm một lời dặn: hai hòn đá của ta chỉ là hai hòn đá. Chúng chưa từng là một mảnh, và cộng hai biểu đồ của chúng lại thì không ra Mặt Trăng.

::: figure fig:ppm-check-notch-or-hill {fig=e4-05-check-notch-or-hill width=1}
Ba biểu đồ bỏ trống europium. Dòng chữ cho biết chuyện gì đã xảy ra với mỗi thứ. Hãy vẽ điểm ấy vào: phía trên đường, nằm trên đường hay phía dưới?
:::

::: check chk:ppm-missing-europium
1. Vẽ ba điểm còn thiếu trong @fig:ppm-check-notch-or-hill, và nêu lí do cho mỗi điểm bằng một dòng.
2. Một khối nóng chảy có $\mathrm{Sm}_\mathrm{N} = 40$, $\mathrm{Eu}_\mathrm{N} = 15$ và $\mathrm{Gd}_\mathrm{N} = 30$. Tính $\mathrm{Eu/Eu^{*}}$.
3. Đoạn đầu trang này viết "khoảng 31". Con số ấy từ đâu ra?
4. Một thứ basalt hình thành ở nơi nhiều oxygen đến mức mọi nguyên tử europium của nó đều mang ba điện tích. Sau đó plagioclase rời khỏi nó. Bạn chờ đợi gì ở europium?
:::
