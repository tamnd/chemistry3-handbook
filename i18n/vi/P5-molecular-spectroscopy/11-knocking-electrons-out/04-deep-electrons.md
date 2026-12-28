---
title: Những electron ở sâu
source: content/P5-molecular-spectroscopy/11-knocking-electrons-out/04-deep-electrons.md
source_hash: e7f3738a
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một đồng xu lớn hơn {#sec:pes-larger-coin}

Đèn helium trả 21 eV. Hai electron trong cùng của một nguyên tử carbon tốn gần 300 eV. Với chúng, bạn cần một đồng xu khác, một photon tia X. Một ống có nhôm (aluminium) ở trong cho các photon 1487 eV. Những máy như thế có trong nhiều phòng thí nghiệm, sau những bức tường chặn các tia ấy lại.

::: figure fig:pes-lamp-and-x-ray {fig=p5-11-lamp-and-x-ray width=1}
Hai photon, hai độ sâu. Đèn helium hỏi các electron ngoài, là những electron làm nên liên kết. Photon tia X tới được cả các electron ở gần hạt nhân.
:::

::: figure fig:pes-deep-elements {fig=p5-11-deep-electrons-of-elements width=1}
Cái giá của các electron trong cùng của sáu nguyên tố [@williams2000]. Các giá trị của nitơ, oxygen, fluorine và neon thuộc về các chất khí và tính từ electron tự do. Các giá trị của boron (bo) và carbon thuộc về các chất rắn và tính từ một điểm 0 khác, cách đó vài electronvôn.
:::

Từ một nguyên tố sang nguyên tố kế tiếp, cái giá tăng 100 eV trở lên. Không liên kết nào làm được điều đó: các liên kết chỉ làm những cái giá này đổi vài electronvôn. Vậy một vạch loại này nói ngay nó đến từ nguyên tố nào. P1 đã dùng chính những cái giá ấy để dựng các lớp vỏ (P1, @sec:per-the-rest-tells).

::: example ex:pes-two-elements (Một chất khí có hai vạch sâu)
Các photon tia X 1487 eV rọi vào một chất khí. Hai vạch mạnh có các electron với 1077 và 944 eV. Các con số của chất khí này là tự nghĩ ra. Trong nó có những nguyên tố nào? Và đó là khí gì?

*Ước đoán.* Các cái giá là khoảng 400 và khoảng 550 eV. Trong @fig:pes-deep-elements có hai nguyên tố nằm ở đó.

*Lời giải.* $1487 - 1077 = 410$ eV, và $1487 - 944 = 543$ eV. Đó là nitơ và oxygen.

*Kiểm tra.* Carbon sẽ đứng gần 290 eV, với các electron 1200 eV. Không có vạch nào như thế, vậy không có carbon.

*Khí nào?* Hai vị trí không nói được. Đó có thể là không khí, hoặc một trong các hợp chất của nitơ với oxygen. Muốn biết hơn, bạn cần độ mạnh của các vạch, vị trí chính xác của chúng, hoặc một máy đo khác.
:::

## Các láng giềng làm vạch dời chỗ {#sec:pes-neighbours}

Một electron ở sâu không tham gia vào liên kết nào. Nó ở gần hạt nhân của mình và chỉ nghe tin về các láng giềng từ rất xa. Nó có nghe thấy gì không?

::: figure fig:pes-neighbours {fig=p5-11-neighbours-move-the-line width=1}
Bốn nguyên tử carbon trong một phân tử, ethyl trifluoroacetate. Cái giá của các electron trong cùng của chúng là đo được [@mejiarodriguez2021]. Bề rộng của các vạch và độ cao bằng nhau của chúng là vẽ phỏng.
:::

Có. Phân tử trong @fig:pes-neighbours có bốn nguyên tử carbon với bốn kiểu láng giềng. Nguyên tử có ba nguyên tử hydrogen có 291,5 eV. Nguyên tử có một nguyên tử oxygen có 293,2 eV, và nguyên tử có hai nguyên tử oxygen cùng một liên kết đôi có 295,8 eV. Nguyên tử có ba nguyên tử fluorine có 298,9 eV.

Vì sao? Fluorine và oxygen kéo các electron ngoài của nguyên tử carbon về phía mình. Một đám mây có ít electron hơn thì che chắn hạt nhân kém hơn, kể cả đối với các electron ở bên trong. Vì vậy các electron ở sâu bị giữ chặt hơn một chút. *Các láng giềng kéo càng mạnh, cái giá càng cao.* Cả khoảng này là 7 eV, so với 280 eV mà carbon luôn đòi trong mọi trường hợp.

Kai Siegbahn và nhóm của ông ở Uppsala thấy điều này từ năm 1957 trở đi và biến nó thành một phương pháp. Họ gọi nó là ESCA, chữ viết tắt tiếng Anh của phép đo phổ electron cho phân tích hoá học, và ông nhận một nửa giải Nobel Vật lí năm 1981 [@wikipediasiegbahn2026]. Ngày nay phương pháp này cho biết cái gì phủ những lớp ngoài cùng của một chất rắn, vì các electron từ sâu hơn không ra được với trọn năng lượng của mình.

## Cái giá và mức {#sec:pes-price-and-level}

Chúng ta đã dùng tên của các orbital cho các dải. Một dải có phải là một orbital không?

::: law law:pes-minus-the-level (Cái giá gần bằng mức với dấu trừ) {evidence=lab:scf-the-price-of-an-electron lean="none: nhắc lại từ law:scf-koopmans, cùng các giới hạn của nó"}
Với một phân tử có các cặp electron đầy đủ, năng lượng ion hoá thẳng đứng gần bằng năng lượng của orbital mà electron rời đi, với dấu trừ:
$$ E_\mathrm{vertical} \approx -\varepsilon. $$ {#eq:pes-minus-the-level}
Ở đây $E_\mathrm{vertical}$ (vertical: thẳng đứng) là năng lượng ion hoá thẳng đứng. Sai số thường là 0,5 đến 1,5 eV với các electron ngoài, và hàng chục electronvôn với các electron ở sâu nhất. Thứ tự của hai mức nằm gần nhau hơn sai số này có thể ra sai.
:::

Đây là @law:scf-koopmans của Q1, đọc từ phía bên kia. Vế trái là đo được. Vế phải đến từ một mô hình trong đó mỗi electron chuyển động trong trường trung bình của các electron khác.

::: figure fig:pes-level-against-price {fig=p5-11-level-against-price width=1}
Nước: mức tính ra, với dấu trừ, so với cái giá đo được [@marie2024]. Các mức là của Q1. Trên đường thẳng, hai giá trị bằng nhau. Cả bốn điểm đều nằm cao hơn đường ấy.
:::

Vì sao cả bốn mức đều đòi quá nhiều? Mô hình lấy một electron ra và giữ mọi electron khác ở chỗ cũ. Các electron thật thì không chờ. Một lực đẩy đã mất, nên chúng dịch lại gần lỗ trống hơn. Việc ấy giải phóng năng lượng, và photon phải trả ít hơn.

::: figure fig:pes-rearranges {fig=p5-11-what-is-left-rearranges width=1}
Điều mô hình bỏ qua. Trái: tất cả các electron trước đó. Giữa: một electron đã đi, và các electron khác ở yên, như trong mô hình. Phải: các electron khác đã dịch lại gần hơn, và ion nằm thấp hơn. Các đám mây là vẽ phỏng.
:::

Với các electron ở sâu nhất, điều này có tác dụng mạnh nhất. Trong neon, mức đòi 892 eV, và cái giá đo được là 870 eV. Chín electron kia dồn lại gần trong lúc electron ra đi, và việc này tiết kiệm 22 eV.

Mô hình có một chỗ khuyết thứ hai, và nó tác động theo chiều ngược lại. Các electron thật tránh nhau nhiều hơn mô hình biết. Nhờ đó một cặp được lợi về năng lượng, và nó mất phần lợi ấy khi một trong hai electron ra đi. Điều đó làm cái giá thật cao hơn. Với các electron ngoài, hai sai số triệt tiêu nhau một phần, nên mức chỉ lệch ít, và ở vài phân tử nó thậm chí còn đòi quá ít.

Quy tắc còn một giới hạn nữa. Ở 32,4 eV trong nước, người ta không thấy một dải gọn mà thấy các tín hiệu khác quanh nó (Q1, @exr:scf-prices-of-water). Trong lúc một electron ra đi, một electron thứ hai có thể được nâng lên. Khi ấy "một orbital, một dải" chấm dứt. Vậy quy tắc tốt với các electron ngoài, và càng xuống sâu càng kém.

## Đã đo cái gì? {#sec:pes-what-was-measured}

Hãy viết ra điều máy đo cho bạn: một danh sách các động năng và một số đếm cho mỗi động năng. Từ đó bạn được những hiệu giữa *hai trạng thái của cả một hệ*, phân tử lúc trước và ion lúc sau. Một orbital là một hàm trong một mô hình giúp sắp xếp chúng. Trong máy, nó không có thang đo và không có bộ đếm nào.

Đây không phải là một điểm yếu. Cái tên $\pi$ đã nói với bạn rằng dãy sẽ dài, và dãy đã dài. Một cái tên dự báo tốt thì đáng giữ. Nhưng điều được thử là dự báo ấy, còn chính orbital thì không ai nhìn thấy.

::: check chk:pes-what-was-measured
@fig:pes-check-measured có năm câu từ một báo cáo thí nghiệm tự nghĩ ra. Hai câu trong số đó nói quá điều cái máy cho được. Đó là hai câu nào?
:::

::: figure fig:pes-check-measured {fig=p5-11-check-what-was-measured width=1}
Cho @chk:pes-what-was-measured. Năm câu về một phổ của nitơ.
:::

Bây giờ bạn biết con đường từ đồng xu đến công việc, và biết nó dừng ở đâu. Hai trang tiếp theo dành cho chính đôi tay bạn: ba mươi electron trên những tấm thẻ, và ion của nitơ từ một bảng số.
