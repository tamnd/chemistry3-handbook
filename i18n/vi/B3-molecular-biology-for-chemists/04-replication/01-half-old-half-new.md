---
title: Một nửa cũ, một nửa mới
source: content/B3-molecular-biology-for-chemists/04-replication/01-half-old-half-new.md
source_hash: fbc1d784
translator: agent:vi-2026-12
reviewed_by: ""
---

Một mạch của DNA cho bạn biết mạch kia. Đến giờ bạn đã dùng điều này nhiều lần. A đứng đối diện T, G đứng đối diện C, và nếu có ai đưa cho bạn 5′-GATTAC-3′ thì bạn viết được mạch bạn của nó mà không cần nghĩ. Vậy phương án cho một bản chép có vẻ hiển nhiên. Mở chuỗi xoắn ra, viết cho mỗi mạch một mạch bạn, thế là xong: hai chuỗi xoắn ở nơi trước đó có một.

::: definition def:rpl-replication (Sự sao chép) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự sao chép DNA** là việc làm ra hai chuỗi xoắn kép DNA có cùng văn bản từ một chuỗi xoắn kép. Mỗi mạch cũ là *khuôn* cho một mạch mới.
:::

Nhưng hãy dừng ở đây một lát. Năm 1953, đây là một phỏng đoán, mà phỏng đoán thì rẻ. Làm sao bạn *tìm ra* các mạch cũ đi về đâu? Bạn không nhìn thấy chúng. Nguyên tử cũ và nguyên tử mới trông như nhau.

## Ba phương án {#sec:rpl-three-plans}

Ta hãy công bằng và viết ra cả những phương án khác.

- *Nguyên.* Chuỗi xoắn cũ làm ra một chuỗi mới bên cạnh nó và vẫn ở nguyên với nhau. Sau một lần nhân đôi, có một chuỗi xoắn hoàn toàn cũ và một chuỗi xoắn hoàn toàn mới.
- *Nửa.* Hai mạch rời nhau. Mỗi chuỗi trong hai chuỗi xoắn có một mạch cũ và một mạch mới.
- *Trộn.* Chuỗi xoắn bị cắt thành những mẩu ngắn, rồi các mẩu cũ và mới được ráp lại với nhau. Mạch nào cũng là một tấm vải chắp.

::: figure fig:rpl-three-plans {fig=b3-04-three-plans width=1}
Ba phương án cho một bản chép, sau một và sau hai lần nhân đôi. Đậm là cũ, nhạt là mới. Hãy nhìn hàng sau một lần nhân đôi: ở hai phương án nào thì mọi chuỗi xoắn nặng bằng nhau?
:::

Cả ba cuối cùng đều cho đúng văn bản. Văn bản không thể nói cho bạn biết phương án nào là thật. Bạn cần một cái nhãn trên các nguyên tử cũ, một cái nhãn cân được.

## Khối lượng của một chữ {#sec:rpl-weight}

Matthew Meselson và Franklin Stahl đã chọn nitơ. Chữ nào cũng có nitơ, và nitơ có hai loại không phân rã, ¹⁴N và ¹⁵N. Loại thứ hai có thêm một neutron. Một tế bào sống bằng nitơ nặng dựng nên DNA nặng. Hoá học thì như nhau, còn khối lượng thì không.

Nặng hơn bao nhiêu? Chưa đến một phần trăm. Bây giờ phải có ai đó nhìn thấy một phần trăm ấy, và đây là chỗ khéo. Hãy hình dung một muối nặng của caesium tan trong nước, quay nhanh trong một thời gian dài. Muối dồn xuống phía đáy một chút, vì vậy ở đó chất lỏng đặc hơn ở phía trên một chút. DNA trong chất lỏng này chìm ở nơi chất lỏng nhẹ hơn nó và nổi lên ở nơi chất lỏng nặng hơn. Nó dừng lại ở đúng độ cao mà hai bên bằng nhau. Vậy mỗi loại DNA làm thành một dải mảnh ở độ cao riêng của nó. Hai loại của năm 1958 lệch nhau 0,014 g/cm³ và đứng tách hẳn ra [@meselson1958].

::: example ex:rpl-heavy-by-how-much (Nặng hơn bao nhiêu?)
Ta có tìm được con số này từ công thức không? Một cặp A và T có 7 nguyên tử nitơ, một cặp G và C có 8. *E. coli* có 51 phần trăm G và C, vậy trung bình là
$$ \qty{0.49}{} \times 7 + \qty{0.51}{} \times 8 = \qty{7.51}{} . $$
Mỗi ¹⁵N nặng hơn 0,997 g/mol, và như thế một cặp nặng thêm 7,49 g/mol. Trong chất lỏng caesium, phosphate nào cũng có một ion caesium bên cạnh. Khi ấy một cặp có khối lượng khoảng 882 g/mol. Phần thay đổi là $7{,}49/882 = 0{,}85$ phần trăm.

Các neutron thêm vào không chiếm chỗ. Vậy khối lượng riêng tăng lên cùng một tỉ lệ. DNA nhẹ có $\qty{1.71}{g/cm^3}$, và
$$ \qty{0.0085}{} \times \qty{1.71}{g/cm^3} = \qty{0.0145}{g/cm^3} . $$
Thức ăn của năm 1958 có 96,5 phần trăm loại nặng chứ không phải 100. Điều này đưa con số xuống 0,0140. *Và bài báo đã đo được 0,014.*
:::

## Hai bức hình {#sec:rpl-two-pictures}

Bây giờ đến thí nghiệm. Tế bào lớn lên trên nitơ nặng cho đến khi toàn bộ DNA của chúng nặng. Rồi chúng nhận nitơ nhẹ, nhiều gấp mười lần. Từ lúc ấy, mạch mới nào cũng nhẹ. Người ta lấy mẫu trong suốt bốn thế hệ, và mỗi mẫu quay trong 20 giờ.

Lúc bắt đầu có một dải, ở chỗ nặng. Sau *một* thế hệ lại có một dải. Nó không ở chỗ nặng và cũng không ở chỗ nhẹ. Nó đứng giữa hai chỗ ấy, ở 50 phần trăm đường đi, với độ không chắc chắn 2 phần trăm.

Hãy lấy các phương án của @fig:rpl-three-plans và gạch đi những gì không khớp. Phương án *nguyên* đòi lúc này có hai dải, một nặng và một nhẹ. Chỉ có một. Vậy phương án này bị loại, và chỉ tốn một bức hình.

Nhưng *nửa* và *trộn* đều cho một dải ở giữa. Vậy hãy đợi thêm một thế hệ. Phương án *trộn* làm loãng đều các nguyên tử cũ: lại một dải, bây giờ ở một phần tư đường đi. Phương án *nửa* cho hai dải, một vẫn ở giữa và một ở chỗ nhẹ. Bức hình thứ hai có hai dải, và chúng đậm đúng như nhau. *Trộn* cũng bị loại.

::: figure fig:rpl-bands {fig=b3-04-bands-of-1958 width=1}
Các dải sau 0 đến 4 lần nhân đôi, tính cho phương án *nửa*. Dải giữa không bao giờ mất. Mỗi lần nó lại chiếm một phần nhỏ hơn của cả lượng, vì DNA nhẹ tăng lên còn nó thì không.
:::

::: definition def:rpl-semiconservative (Sự sao chép bán bảo toàn) {lean="none: một định nghĩa, không có gì để chứng minh"}
**Sự sao chép bán bảo toàn** là kiểu sao chép mà mỗi chuỗi xoắn kép mới có trọn một mạch của chuỗi xoắn cũ và một mạch mới. "Bán" là một nửa, và "bảo toàn" nói rằng nửa ấy được giữ lại.
:::

::: example ex:rpl-bands (Đếm các mạch cũ)
Hãy bắt đầu với một chuỗi xoắn nặng. Nó có hai mạch nặng, và sẽ không bao giờ có nhiều hơn hai mạch ấy. Sau $n$ lần nhân đôi, có $2^n$ chuỗi xoắn. Hai chuỗi trong số đó có một mạch nặng, vậy phần của dải giữa là
$$ \frac{2}{2^n} . $$
Với $n = 1, 2, 3, 4$, nó là 100; 50; 25 và 12,5 phần trăm. Phần còn lại là nhẹ.

*Kiểm tra.* Sau bốn lần nhân đôi có bao nhiêu mạch nặng? 16 chuỗi xoắn, 12,5 phần trăm của chúng là hai, và mỗi chuỗi có một mạch. Hai. Sổ sách khớp.
:::

Đây là một công trình gọn gàng hiếm thấy. Hãy xem nó cần ít đến thế nào: một cái nhãn, một tính chất đo được, và ba phương án đã viết ra *trước khi* có ai nhìn. Không có danh sách các phương án thì các dải chỉ là những vạch đẹp mắt.

## Khi các tế bào không đều bước {#sec:rpl-not-in-step}

Một mẻ tế bào thật không phải là một đại đội lính. Khi bạn lấy mẫu sau nửa thế hệ, một số tế bào đã chép xong DNA của chúng và những tế bào khác thì chưa. Khi ấy bạn thấy hai dải, dải nặng và dải giữa. Dải nặng mờ dần trong khi dải giữa đậm lên.

Có thể tính được điều này. Sau $g$ thế hệ, lượng DNA đã tăng lên $2^g$ lần. Khi $g$ nhỏ hơn 1, phần của dải nặng là $2^{1-g} - 1$. Từ $g = 1$ trở đi, phần của dải giữa là $2^{1-g}$. (Bài tập @exr:rpl-one-in-ten đi xa hơn từ chỗ này.)

::: figure fig:rpl-slide {fig=b3-04-slide-the-doublings interactive=slide-the-doublings width=1}
Phần của ba loại DNA theo số thế hệ. Trên màn hình, bạn dời thời gian, và các dải trong ống thay đổi theo. Loại nặng mất hẳn sau một thế hệ. Loại ở giữa không bao giờ mất.
:::

Ở @lab:rpl-bands-of-1958, bạn so các đường cong này với bảy phần mà chúng tôi đọc từ bài báo.

::: check chk:rpl-start-in-light
::: figure fig:rpl-check-light {fig=b3-04-check-start-in-light width=1}
Thí nghiệm theo chiều ngược lại. Các tế bào lớn lên trên nitơ nhẹ rồi được chuyển sang nitơ nặng.
:::

1. Bức hình nào từ a đến d trong @fig:rpl-check-light cho thấy DNA sau một thế hệ?
2. Bức nào cho thấy nó sau hai thế hệ?
3. Một trong các bức hình sẽ ủng hộ phương án *nguyên*. Bức nào?
:::
