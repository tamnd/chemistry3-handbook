---
title: Tinh thể trộn chọn màu
source: content/M3-materials-chemistry/06-conductors-and-gaps/05-mixed-crystals-choose-the-colour.md
source_hash: 9c4c1e97
translator: agent:vi-2026-12
reviewed_by: ""
---
Gallium nitride có vùng cấm 3,4 eV. Ánh sáng của nó là tử ngoại, và không ai nhìn thấy. Indium nitride có vùng cấm chỉ khoảng 0,7 eV [@talwar2025]. Ánh sáng của nó nằm sâu trong vùng hồng ngoại, và cũng không ai nhìn thấy. Đèn xanh lam không làm từ chất nào trong hai chất ấy. Nó làm từ cả hai.

## Một tinh thể ở giữa hai tinh thể {#sec:jnc-mixture}

Gallium và indium đứng trong cùng một nhóm. Chúng đem đến cùng một số electron, nên indium ở chỗ của gallium *không* phải là chất pha tạp. Nó không cho hạt tải điện nào và không lấy hạt nào. Nó to hơn, và giữ electron của mình lỏng hơn một chút. Bạn biết hai người họ hàng như thế làm được gì. Chúng chia nhau các chỗ trong một tinh thể theo tỉ lệ nào cũng được, hoặc theo một số tỉ lệ, và ta gọi đó là dung dịch rắn (@sec:fex-solid-solution). Công thức của nó có một chữ cái: $\ce{In}_x\ce{Ga}_{1-x}\ce{N}$. Chữ $x$ là phần các chỗ của kim loại mà indium đã chiếm.

Vậy đây là một cái núm vặn. Vặn $x$, và vùng cấm trượt từ đầu này sang đầu kia. Chất pha tạp thay đổi *số* hạt tải điện, với một nguyên tử trong một triệu hay trong một nghìn. Trộn thì thay đổi *vùng cấm*, và muốn thế thì cần nhiều nguyên tử trong một trăm. Đó là hai tay nghề, và điốt dùng cả hai.

::: figure fig:jnc-family {fig=m3-06-gaps-of-the-family width=1}
Vùng cấm theo khoảng cách giữa các hàng xóm, cho một số tinh thể gồm một nguyên tố nhóm 13 và một nguyên tố nhóm 15. Dải màu là những gì mắt nhìn thấy. Đường kẻ nối hai tinh thể trộn được với nhau. Ô vuông là một vùng cấm thuộc loại xấu, và lát nữa ta sẽ gặp nó. Vùng cấm lấy từ [@strehlow1973] và [@talwar2025], khoảng cách tính từ các ô mạng trong [@wikipedialatticeconstant2026].
:::

Hãy nhìn @fig:jnc-family. Vùng cấm lớn đi với liên kết ngắn, như bạn đã biết từ kim cương, silicon và germanium. Đèn đỏ và đèn cam đến từ các phosphide, còn đèn xanh lam và phần lớn đèn lục đến từ các nitride. Gallium arsenide nằm trong vùng hồng ngoại. Nó chứa arsenic, và chất này độc khi ra khỏi tinh thể [@ntparsenic2021]. Trong đèn, nó bị khoá chặt bên trong, và không ai đập vỡ điốt nào cả.

## Đường thẳng bị cong {#sec:jnc-bend}

Nếu bạn trộn mỗi thứ một nửa thì vùng cấm có nằm ở chính giữa không? Với cạnh của ô mạng, đường thẳng là một quy tắc tốt (@law:fex-vegard). Với vùng cấm thì không. Vùng cấm của hỗn hợp phần lớn nằm *dưới* đường thẳng. Người ta dùng một đường có độ cong:

$$
E_\mathrm{g}(x) = (1-x)\,E_\mathrm{A} + x\,E_\mathrm{B} - b\,x(1-x) .
$$ {#eq:jnc-mix}

Ở đây $E_\mathrm{A}$ và $E_\mathrm{B}$ là vùng cấm của hai đầu, còn $b$ là một con số được chọn cho khớp với các phép đo, *độ cong*. Ở hai đầu, số hạng cuối bằng 0, và ở giữa nó lớn nhất, bằng $b/4$.

::: figure fig:jnc-slide {fig=m3-06-slide-the-mixture width=1 interactive=gap-of-a-mixture}
Vùng cấm của indium gallium nitride theo phần indium, một mô hình có 3,42 và 0,70 eV ở hai đầu. Hai chấm là những chiếc đèn mà người ta đã làm ra [@gorczyca2026]. Trong hình động, bạn chọn phần indium và độ cong.
:::

::: example ex:jnc-mixture (Bao nhiêu indium thì ra xanh lam?)
*Phần indium nào cho ánh sáng 467 nm?*

*Vùng cấm.* $1239{,}84/467 = 2{,}655$ eV. Nó thấp hơn gallium nitride 0,765 eV.

*Với đường thẳng.* Cả quãng là $3{,}42 - 0{,}70 = 2{,}72$ eV. Vậy $x = 0{,}765/2{,}72 = 0{,}28$.

*Với độ cong.* Một nghiên cứu về màng mỏng thấy $b = 1{,}43$ eV khớp với các phép đo của mình [@talwar2025]. Bây giờ $0{,}765 = 2{,}72x + 1{,}43x(1-x)$. Thử $x = 0{,}2$: vế phải là $0{,}544 + 0{,}229 = 0{,}773$. Thế là đã quá một chút xíu, nên $x = 0{,}198$.

*Nhìn lại.* 28 phần trăm hay 20 phần trăm? Hãy nhìn vào những chiếc đèn. Một chiếc đèn xanh lam có 15 phần trăm indium trong lớp mỏng cho ánh sáng 435 nm [@gorczyca2026]. Với phần indium ấy, độ cong cho 438 nm, còn đường thẳng cho 412 nm. Vậy cần có độ cong.
:::

Kết quả này chắc đến đâu? Kém chắc hơn hai chữ số kia gợi ra. Cũng nghiên cứu ấy đọc được vùng cấm 1,94 eV từ các màng có một nửa là indium. Ở đó, độ cong 1,43 eV cho 1,70 eV, và phải một độ cong gần 0,5 eV mới khớp. Trước năm 2003, người ta thậm chí tin rằng vùng cấm của indium nitride ở gần 2 eV, vì các tinh thể của họ chưa đủ tốt [@talwar2025]. Và có một chiếc đèn lục với 25 phần trăm indium cho ánh sáng 530 nm [@gorczyca2026], trong khi độ cong 1,43 eV nói 502. Lớp phát sáng trong đèn chỉ dày vài nanômét, và trong tinh thể này có một điện trường mạnh bên trong làm các vùng nghiêng đi. Vì thế photon nhỏ hơn vùng cấm. Vậy hãy đọc @eq:jnc-mix như một tấm bản đồ có sai số 0,1 đến 0,2 eV. Nó cho bạn biết hướng đi và chữ số đầu tiên.

## Vì sao màu lục lại khó {#sec:jnc-green}

Vậy thêm một chút indium nữa thì bạn có màu lục, thêm nữa thì có màu đỏ. Trên giấy, thế là xong. @fig:jnc-green cho thấy điều đã xảy ra trong các phòng thí nghiệm.

::: figure fig:jnc-green {fig=m3-06-green-is-hard width=1}
Số photon ra trên 100 electron vào, theo bước sóng, cho từng chiếc đèn bằng indium gallium nitride trong các bài báo từ năm 2006 đến năm 2025. Các giá trị được tập hợp trong [@gorczyca2026]. Mỗi dấu là một chiếc đèn. Vòng rỗng là những chiếc đèn bé xíu trong bộ sưu tập ấy: micro-LED, nano-LED và dây nano.
:::

Gần 450 nm, những chiếc đèn tốt nhất biến hơn 80 trong 100 electron thành photon ra được bên ngoài. Quá 600 nm thì chỉ còn khoảng 10 hoặc ít hơn. Có ba lí do, và lí do nào cũng là hoá học.

- *Vị khách quá to.* Ô mạng của indium nitride rộng hơn của gallium nitride khoảng 11,6 phần trăm [@gorczyca2026]. Một ít indium thì vừa chỗ. Có nhiều thì lớp ấy bị căng, các nguyên tử nằm sai chỗ, và indium tụ lại ở vài điểm. Ở những chỗ hỏng như thế, electron rơi mà không cho ánh sáng.
- *Điện trường bên trong tăng lên.* Nó kéo electron về một mặt của lớp mỏng và lỗ trống về mặt kia. Chúng gặp nhau ít hơn.
- *Họ hàng không giúp được.* Từ phía màu đỏ, người ta có thể đi đến bằng các phosphide. Nhưng dưới khoảng 570 nm, vùng cấm của chúng trở thành loại xấu [@jiang2015greengap].

*Loại xấu* là gì? Trong một số tinh thể, đáy của vùng trên và đỉnh của vùng dưới không khớp với nhau. Hai làn sóng có bước sóng khác nhau trong tinh thể, và photon không bù được chỗ chênh ấy. Electron phải chờ cho đến khi một cú rung của các nguyên tử giúp nó, và thường thì chuyện khác đã xảy ra trước. Vùng cấm như thế gọi là *gián tiếp*. Silicon có vùng cấm gián tiếp. Vì vậy silicon lấy ánh sáng và làm được pin mặt trời tốt, nhưng làm đèn thì tồi. Gallium nitride và gallium arsenide có vùng cấm *trực tiếp*, và chúng phát sáng tốt. Gallium phosphide có vùng cấm gián tiếp 2,2 eV. Khi trộn nó với arsenide, hỗn hợp chỉ là trực tiếp chừng nào phần phosphorus còn dưới 45 phần trăm [@nobelphysics2014background].

Vậy tinh thể cho một chiếc đèn phải qua ba câu hỏi, không phải một. Vùng cấm có đúng không? Nó có trực tiếp không? Có làm được cả phía loại n lẫn phía loại p không? Gallium nitride qua được hai câu đầu ngay từ đầu. Câu thứ ba phải chờ đến cuối những năm 1980. Đó là một phần lớn của lời giải cho câu đố ba mươi năm.

## Từ đỏ đến trắng {#sec:jnc-white}

::: figure fig:jnc-timeline {fig=m3-06-from-red-to-white width=1}
Một thế kỉ ánh sáng từ tinh thể, theo [@nobelphysics2014background] và [@wikipediaoleglosev2026].
:::

@fig:jnc-timeline đáng để nhìn chậm. Năm 1907, có người thấy một tinh thể sáng lên khi chạm vào một sợi dây. Trong những năm 1920, Oleg Losev nghiên cứu thứ ánh sáng ấy ở Nga và viết về nó. Chưa ai giải thích được nó khi người ta chưa biết đến các vùng. Năm 1962 có ánh sáng hồng ngoại và ánh sáng đỏ từ các lớp tiếp giáp. Chiếc đèn xanh lam sáng của năm 1994 biến 2,7 trong 100 electron thành photon. Hồi đó, đó là chuyện chấn động. Ngày nay, thế là phí phạm.

Có xanh lam thì trắng ở ngay gần. Một lớp bột trên con chip xanh lam nhận một phần các photon xanh lam và trả lại những photon vàng. Xanh lam và vàng cùng nhau trông như trắng. Tập E1 kể chuyện này, và ở đó bạn cũng tính xem lớp bột tốn bao nhiêu (@ex:led-lost). Một photon 450 nm có 2,76 eV, còn một photon 560 nm chỉ có 2,21. Phần còn lại ở lại trong lớp bột thành nhiệt. Đèn xanh lam nuôi được bột vàng. Đèn vàng thì chẳng bao giờ nuôi được bột xanh lam. Vậy photon có năng lượng *lớn nhất* phải đến trước, và đó là photon khó làm ra nhất.

::: check chk:jnc-mixing
::: figure fig:jnc-check-mix {fig=m3-06-check-mix-a-colour width=1}
Mô hình của @fig:jnc-slide với độ cong 1,43 eV. Một đường kẻ đánh dấu năng lượng của một photon 520 nm.
:::

1. Hãy đọc từ @fig:jnc-check-mix xem mô hình cho phần indium nào với 520 nm. Đèn thật cần nhiều hơn hay ít hơn?
2. Indium trong gallium nitride là chất cho, chất nhận, hay không phải cả hai?
3. Aluminium nitride có vùng cấm gần 6 eV [@strehlow1973]. Bạn cho một ít nhôm vào gallium nitride. Ánh sáng dời về phía nào?
4. Vì sao một pin mặt trời bằng silicon không phải là chiếc đèn tốt khi bạn cho dòng điện chạy qua nó?
:::
