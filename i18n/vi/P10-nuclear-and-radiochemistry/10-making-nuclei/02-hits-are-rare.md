---
title: Bắn trúng là chuyện hiếm
source: content/P10-nuclear-and-radiochemistry/10-making-nuclei/02-hits-are-rare.md
source_hash: ada19bca
translator: agent:vi-2026-12
reviewed_by: ""
---

Một hạt có thường trúng một hạt nhân không? Ở Paris, gần như tất cả các hạt alpha đã không làm gì cả. Không thể nào khác được, và bạn chỉ cần một cái thước để thấy vì sao.

## Một chấm trên sân bóng {#sec:mkn-dot}

Một nguyên tử nhôm rộng khoảng 0,29 nm. Hạt nhân của nó có bán kính khoảng $1{,}2\ \mathrm{fm} \times \sqrt[3]{27}$ = 3,6 fm, theo quy tắc rằng một hạt nhân có $M$ hạt thì có thể tích gấp $M$ lần thể tích của một hạt. Nguyên tử rộng gấp khoảng 40 000 lần hạt nhân của nó.

Hãy phóng hạt nhân to bằng một hạt cát, 1 mm. Khi ấy nguyên tử rộng 40 m, và hạt nhân kế bên nằm cách đó 40 m. Nếu bạn nhắm mắt ném một hạt cát thứ hai qua sân này, gần như lần nào nó cũng trượt (@fig:mkn-target).

::: figure fig:mkn-target {fig=p10-10-target-board width=1}
Bên trái: một lá mỏng dưới con mắt của một hạt, như một tấm bảng rộng có vài cái chấm. Các chấm được vẽ to hơn thật vài nghìn lần, nếu không thì bạn chẳng thấy chúng. Bên phải: trúng hay trượt là chuyện của diện tích.
:::

Hạt nhân che diện tích của một hình tròn, $\pi r^2$. Với nhôm, đó là $\pi \times (3{,}6\ \mathrm{fm})^2$ = 41 fm², tức $4{,}1 \times 10^{-25}$ cm². Viết những con số như thế thật phiền. Vì vậy có một đơn vị mang trong tên một câu đùa: *barn*, tiếng Anh là cái nhà kho, kí hiệu b, bằng $10^{-24}$ cm² [@wikipediabarn2026]. Đối với một hạt, bắn trúng một hạt nhân lớn cũng dễ như bắn trúng một cái nhà kho. Hình tròn của nhôm có 0,41 b.

::: example ex:mkn-covered (Bao nhiêu phần của một lá là hạt nhân?)
*Câu hỏi.* Một lá nhôm mỏng dày 0,015 mm. Các hạt nhân che phần nào của diện tích lá?

*Hãy đoán trước.* Lá dày khoảng 50 000 nguyên tử, vậy có lẽ nó kín hết chăng?

*Cách làm.* Một xentimét vuông của lá có khối lượng $0{,}0015\ \mathrm{cm} \times 2{,}70\ \mathrm{g/cm^3}$ = 4,05 mg. Đó là $1{,}50 \times 10^{-4}$ mol, tức $9{,}0 \times 10^{19}$ hạt nhân. Mỗi hạt nhân che $4{,}1 \times 10^{-25}$ cm². Tất cả cùng che
$$ \qty{9.0}{} \times 10^{19} \times \qty{4.1}{} \times 10^{-25}\ \mathrm{cm^2} = \qty{3.7}{} \times 10^{-5}\ \mathrm{cm^2} . $$
Đó là một phần trong 27 000 của xentimét vuông ấy.

*Nhìn lại.* Lá không cho ánh sáng đi qua, vậy mà nó gần như rỗng. Ánh sáng gặp các electron. Đây mới chỉ là hình học. Một hạt đến gần hạt nhân có làm gì nó hay không lại là câu hỏi tiếp theo.
:::

## Một kích thước không phải là kích thước {#sec:mkn-not-a-size}

Nếu trúng hay trượt chỉ là chuyện của các hình tròn, bạn có thể dừng ở đây. Nhưng không phải vậy. Có loại hạt nhân bắt một neutron chậm nhiều gấp bao nhiêu lần so với mức hình tròn của nó cho phép. Có loại khác thì hầu như không bao giờ bắt. Vậy người ta giữ lại hình ảnh hình tròn và bỏ kích thước của nó. Bạn đếm xem một phản ứng xảy ra thường xuyên đến mức nào, rồi hỏi: một hình tròn *phải* lớn bao nhiêu thì mới bị trúng thường xuyên đến thế?

::: definition def:mkn-cross-section (Tiết diện hạt nhân) {lean="none: một định nghĩa"}
**Tiết diện hạt nhân** $\sigma$ của một hạt nhân đối với một phản ứng nào đó là diện tích cho ra đúng số phản ứng đo được. Nếu mỗi giây có $\phi$ hạt đi qua mỗi xentimét vuông, và có $N$ hạt nhân nằm trên đường của chúng, thì
$$ R = N \sigma \phi $$ {#eq:mkn-rate}
phản ứng xảy ra trong một giây. Đơn vị là barn, 1 b = $10^{-24}$ cm².
:::

@eq:mkn-rate đúng cho một lớp mỏng, trong đó không hạt nhân nào đứng trong bóng của hạt nhân khác. Hãy thử nó bằng các đơn vị: một con số, nhân cm², nhân 1/(cm² s), là một con số trong mỗi giây.

Tiết diện thuộc về *ba* thứ cùng lúc: thuộc về hạt nhân, về hạt bay đến với tốc độ của nó, và về phản ứng. Cùng một hạt nhân có một tiết diện cho "một proton đi ra" và một tiết diện khác cho "một neutron đi ra". Nó không phải là tính chất của riêng hạt nhân, như điện tích.

Vì sao tốc độ lại quan trọng? Có hai câu chuyện, và chúng chỉ về hai hướng ngược nhau (@fig:mkn-size).

- *Neutron không có điện tích.* Không gì cản nó. Nó càng chậm thì càng ở gần hạt nhân lâu, và càng hay bị bắt. Với nhiều hạt nhân, tiết diện tăng theo một chia cho tốc độ.
- *Hạt alpha và proton có điện tích dương,* giống hạt nhân. Hạt chậm bị đẩy ra từ rất lâu trước khi chạm vào. Chỉ hạt nhanh mới đến gần được. Vậy tiết diện bắt đầu gần không rồi leo lên rất dốc.

::: figure fig:mkn-size {fig=p10-10-size-that-is-not-a-size width=1}
Một hạt nhân, hai vị khách. Với neutron không điện tích, hình tròn biểu kiến co lại khi tốc độ tăng. Với một hạt mang điện tích dương, hầu như không có hình tròn nào cho đến khi nó nhanh. Đường xám là hình tròn thật. Các đường cong là hình phác với các con số tự nghĩ ra, không phải số liệu.
:::

Vì thế, những phản ứng đầu tiên được làm với các nguyên tố nhẹ. Nitrogen (nitơ) có 7 proton và nhôm có 13, và một hạt alpha sinh ra từ phân rã có thể đến gần chúng. 79 proton của vàng thì hất nó trở lại, như bạn đã thấy trong Tập S13.

## Ai trả tiền? {#sec:mkn-who-pays}

Còn một lí do nữa khiến một cú va có thể là vô ích. Với một phản ứng hoá học, bạn hỏi $\Delta H$. Ở đây, bạn hỏi cái cân. Nếu các hạt nhân sau phản ứng nhẹ hơn các hạt nhân trước phản ứng, thì phần khối lượng thiếu đã thành năng lượng. Nếu chúng nặng hơn, thì phải có ai đó mang năng lượng đến: viên đạn, bằng tốc độ của nó.

Chúng tôi viết $Q$ cho năng lượng mà một phản ứng giải phóng. Với khối lượng tính theo đơn vị khối lượng nguyên tử:
$$ Q = (m_\text{trước} - m_\text{sau}) \times \qty{931.494}{}\ \mathrm{MeV/u} . $$ {#eq:mkn-q}
Bạn có thể đặt vào đó khối lượng của cả nguyên tử lấy từ bảng. Các electron tự triệt tiêu, vì điện tích ở hai bên bằng nhau.

::: example ex:mkn-energy-in-and-out (Một cái cho, một cái lấy)
*Câu hỏi.* Phản ứng nào giải phóng năng lượng: một neutron gặp nitrogen-14 và làm bật ra một proton, hay một hạt alpha gặp nhôm-27 và làm bật ra một neutron? Các khối lượng lấy từ bản đánh giá khối lượng nguyên tử năm 2020, như dịch vụ Live Chart đưa ra [@iaealivechart2026].

*Hãy đoán trước.* Bạn không đoán được. Các khối lượng chỉ khác nhau ở chữ số thập phân thứ ba hoặc thứ tư, và vì thế người ta cần một cái bảng.

*Cách làm,* tính bằng u:

| Phản ứng | trước | sau | hiệu | $Q$, MeV |
| --- | --- | --- | --- | --- |
| ¹⁴N + n → ¹⁴C + p | 14,003074 + 1,008665 | 14,003242 + 1,007825 | +0,000672 | +0,63 |
| ²⁷Al + α → ³⁰P + n | 26,981538 + 4,002603 | 29,978313 + 1,008665 | −0,002837 | −2,64 |

Phản ứng thứ nhất cho 0,63 MeV. Phản ứng thứ hai tốn 2,64 MeV.

*Nhìn lại.* Vậy một neutron hầu như đứng yên cũng biến đổi được nitrogen. Nhôm thì đòi một hạt alpha có tốc độ kha khá. Đối với một phản ứng, 2,64 MeV gấp gần một triệu lần một liên kết hoá học. @fig:mkn-pay đặt cả hai cạnh ba phản ứng khác.
:::

::: figure fig:mkn-pay {fig=p10-10-pay-or-gain width=1}
Năm phản ứng của chương này trên một thang năng lượng, tính bằng MeV cho một phản ứng. Những bước đi xuống giải phóng năng lượng. Những bước đi lên phải do viên đạn trả.
:::

Một $Q$ dương là một sự cho phép chứ không phải một lời hứa. Bạn biết điều này từ hoá học: giấy và không khí được phép cháy, vậy mà cuốn sách trên tay bạn không cháy. Với lithium-7 (liti) và một proton, $Q$ là +17,3 MeV, thế nhưng một proton chậm vẫn không làm gì, vì điện tích giữ hai bên cách xa nhau.

::: check chk:mkn-does-it-need-energy
@fig:mkn-check-energy cho các khối lượng của hai phản ứng, trước và sau.

1. Phản ứng nào trong hai giải phóng năng lượng, và bao nhiêu?
2. Một neutron hầu như đứng yên có khởi động được phản ứng kia không?
3. Oxygen (oxi) chiếm một phần năm không khí. Một neutron chậm không biến nó thành carbon-13. Hàng nào nói điều đó?
:::

::: figure fig:mkn-check-energy {fig=p10-10-check-does-it-need-energy width=1}
Dùng cho @chk:mkn-does-it-need-energy. Khối lượng tính theo đơn vị khối lượng nguyên tử.
:::
