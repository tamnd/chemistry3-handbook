---
title: Những sợi như con giun
source: content/P8-surface-and-colloid-chemistry/09-shape-from-packing/02-worms.md
source_hash: d7de276f
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy dốc ngược một chai dầu gội rồi dựng nó lại. Một bọt khí ở trong đi lên chậm đến mức bạn đếm được tới mười. Vậy mà trong chai phần lớn là nước, và nhiều khi chẳng có chất keo nào làm cho nó đặc. Cái gì khiến nước cư xử như thế?

## Một cái que có hai đầu {#sec:pck-ends}

Hãy lấy người dẫn đường của chúng ta và cho thêm muối ăn. Muối che điện tích của các đầu khỏi nhau (@sec:mcl-salt). Chúng xích lại gần, $a$ nhỏ đi, và $p$ tăng lên. Khi $a$ giảm từ 0,60 xuống 0,50 nm², $p$ tăng từ 0,35 lên 0,42. Ta đang ở giữa những cái que.

Nhưng một cái que *dài* bao nhiêu? Số xếp không cho biết. Nó chỉ nói về phần giữa, mà mỗi đoạn của phần giữa thì tốt như nhau. Hai đầu que thì khác (@fig:pck-rod-caps). Ở đó que phải khép lại bằng một nửa quả cầu, và trong nửa quả cầu mỗi đầu phân tử có 0,63 nm² chỗ, nhiều hơn mức nó muốn lúc này. Vậy một đầu que tốn một cái giá, và *que nào cũng có hai đầu, dài ngắn thế nào cũng vậy*.

::: figure fig:pck-rod-caps {fig=p8-09-rod-has-two-caps width=1}
Hai cái que ngắn và một cái que dài có cùng số phân tử. Que dài đã tiết kiệm được hai cái chỏm. Ở chỏm, các đầu phân tử đứng quá xa nhau, và dầu lộ ra.
:::

Hãy nối hai cái que lại, đầu này vào đầu kia, thế là mất đi hai cái chỏm. Việc ấy tiết kiệm được năng lượng $E$, cái giá của hai chỏm gộp lại. Nhưng bây giờ trong nước chỉ còn một vật tự do thay cho hai, và hỗn hợp đã mất một phần sự mất trật tự của nó. Vậy các que cứ dài ra cho đến khi hai bên cân bằng. Định luật tác dụng khối lượng cho kết quả, và bạn có thể tự suy ra ở @exr:pck-worm-length:
$$ \bar N \approx \sqrt{X}\;\mathrm{e}^{E/2k_\mathrm{B}T} . $$ {#eq:pck-worm}
Ở đây $\bar N$ là số phân tử trung bình trong một que, còn $X$ là phần của xà phòng trong tất cả các phân tử của dung dịch.

::: example ex:pck-worm (Thêm mười cú huých)
*Câu hỏi.* Cứ một nghìn phân tử thì có một phân tử xà phòng, $X = 0{,}001$. Các que dài bao nhiêu khi hai cái chỏm tốn 20 hoặc 30 $k_\mathrm{B}T$? Một cái que bán kính 1,67 nm chứa 25 phân tử trong mỗi nanômét.

*Cách làm.* $\sqrt{0{,}001} = 0{,}0316$. Với $E = 20\,k_\mathrm{B}T$ ta được $\bar N = 0{,}0316 \times \mathrm{e}^{10} = 700$, một cái que dài 28 nm. Với $E = 30\,k_\mathrm{B}T$ thì là $0{,}0316 \times \mathrm{e}^{15} = 103\,000$, tức 4100 nm, hay 4 µm.

*Nhìn lại.* Giá của hai cái chỏm tăng thêm một nửa, mà các que dài gấp 150 lần. *Một chiều dài treo trên một hàm mũ là thứ rất nhạy.* Một chút muối, một chút hơi ấm hay một giọt nước hoa làm nó thay đổi mấy lần, chứ không phải mấy phần trăm.
:::

Một cái que dài 4 µm và dày 4 nm có tỉ lệ của một sợi mì luộc dài hai mét. Nó cũng không cứng. Những sợi như thế uốn cong sau vài chục nanômét [@amin2015], nên chúng cuộn lại như những con giun. Chúng có tên là **micelle dạng sợi**; tiếng Anh gọi chúng là "wormlike", giống như giun.

## Đặc lên, rồi lại loãng ra {#sec:pck-salt-hill}

Những que ngắn lướt qua nhau được. Những sợi dài thì không. Dài quá một mức nào đó, chúng nằm vắt lên nhau, thành một tấm lưới không có nút (@fig:pck-worms-tangle). Muốn rót được chất lỏng ấy, mỗi sợi phải luồn ra khỏi đám rối của các láng giềng. Việc đó mất thời gian, và cái gì mất thời gian thì ta cảm thấy là đặc.

::: figure fig:pck-worms-tangle {fig=p8-09-worms-tangle width=1}
Càng lúc càng nhiều muối. Quả cầu, que ngắn, một tấm lưới gồm những sợi dài, và những sợi đã dính liền với nhau ở các chỗ nối. Lượng xà phòng như nhau trong cả bốn hình.
:::

Vậy càng nhiều muối thì chất lỏng càng đặc? Chỉ đến một mức thôi. Trong một hỗn hợp gồm hai loại xà phòng, giống như trong dầu gội, độ đặc tăng lên cho đến khi có 250 mmol muối ăn trong một lít. Quá mức ấy, nó lại giảm, giảm mãi đến 500 [@amin2015]. @fig:pck-salt-hill vẽ một ngọn đồi như vậy.

::: figure fig:pck-salt-hill {fig=p8-09-salt-hill width=1}
Độ đặc theo lượng muối. Dáng của đường cong là do chúng tôi tự vẽ. Chỉ có vị trí của đỉnh, 250 mmol/L cho một hỗn hợp gồm hai loại xà phòng, là lấy từ một phép đo.
:::

Vì sao nó đi xuống? Các đầu phân tử lại gần nhau hơn nữa, và $p$ đi tiếp từ phía que về phía tấm phẳng. Bây giờ một đầu que thì quá đắt, nhưng một *chỗ nối*, nơi ba nhánh gặp nhau, thì đang rẻ đi. Ở chỗ nối, một phần mặt ngoài gần như phẳng. Một sợi có chỗ nối thì không còn bị kẹt nữa. *Chính chỗ nối trượt được dọc theo sợi*, và đám rối mở ra nhanh hơn một sợi kịp luồn ra. Còn một câu chuyện thứ hai: các sợi có thể đơn giản là ngắn lại. Với hỗn hợp của mình, các tác giả của nghiên cứu thấy các chỗ nối có khả năng hơn, và họ nói rằng chỉ riêng phép đo sự chảy thì không quyết định được [@amin2015]. Chúng ta cũng để ngỏ ở đây.

Đó là lí do người làm dầu gội cân muối rất cẩn thận. Quá tay một chút là chất lỏng chảy khỏi chai như nước.

## Một tấm lưới tự vá {#sec:pck-mends}

Món thạch trong bếp cũng có một tấm lưới. Trong gelatin, lưới gồm những mạch dài níu lấy nhau, và nó ở nguyên như lúc bạn làm ra. Kéo nó suốt một giờ rồi buông tay, nó bật trở lại.

Tấm lưới bằng sợi xà phòng thì khác. Các sợi của nó chỉ được giữ bởi một điều: cần giấu dầu đi. Một sợi đứt ở đâu đó, và hai đầu mới của nó nối vào những sợi khác. Không keo, không liên kết, và sau một giây nó đã là một tấm lưới khác (@fig:pck-worm-breaks).

::: figure fig:pck-worm-breaks {fig=p8-09-worm-breaks-and-joins width=1}
Một tấm lưới sợi bị kéo căng. Một sợi đứt, hai đầu của nó tìm được bạn mới, và sức kéo không còn. Số sợi gần như giữ nguyên.
:::

Vậy điều quan trọng là bạn hỏi *nhanh đến đâu*. Giật cho cái cốc xoay đi, chất lỏng bật trở lại một chút: lưới không kịp vá. Xoay chậm, nó chảy. Giữa hai trường hợp ấy có một khoảng thời gian $\tau$, sau đó tấm lưới quên một lần kéo. Nếu $G$ là độ cứng của lưới trước một cú giật nhanh, thì độ nhớt vào khoảng
$$ \eta \approx G\,\tau $$ {#eq:pck-maxwell}
[@malodemolina2017]. *Một chất lỏng đặc là một tấm lưới lâu quên.*

::: example ex:pck-spring (Độ cứng nhân với thời gian thì ra độ đặc)
*Câu hỏi.* Một chất lỏng chứa sợi xà phòng có độ cứng 100 Pa và quên một lần kéo sau nửa giây. Nó đặc đến đâu? (Các số tròn do chúng tôi đặt ra.)

*Cách làm.* $\eta \approx 100 \times 0{,}5 = \qty{50}{Pa.s}$. Nước có 0,001 Pa·s, vậy chất lỏng này nhớt gấp 50 000 lần nước.

*Nhìn lại.* Một khối thạch gelatin có thể có cùng độ cứng ấy và một $\tau$ dài hàng ngày. $\eta$ của nó lớn đến mức ta thôi gọi nó là chất lỏng. Hai thứ khác nhau ở một khoảng thời gian, không phải ở một chất.
:::

::: check chk:pck-worms
1. Vì sao năng lượng của một cái que có một phần không phụ thuộc vào chiều dài của nó?
2. Giá của hai cái chỏm giảm từ 30 xuống 24 $k_\mathrm{B}T$ vì chất lỏng ấm lên. Các sợi ngắn đi, chỉ còn một phần mấy?
3. Hai chai của cùng một loại dầu gội đều quá loãng. Chai thứ nhất cần thêm muối, còn chai thứ hai cần bớt muối. Sao lại thế được?
4. Một chất lỏng chứa sợi xà phòng nằm trong cái cốc nghiêng suốt một phút. Bạn thấy gì? Bạn thấy gì nếu giật cái cốc?
:::
