---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/05-damage-and-repair/exercises.md
source_hash: 94c4afa1
translator: agent:vi-2026-12
reviewed_by: ""
---

Các mẫu và các mạch không có nguồn đều do chúng tôi đặt ra cho trang này. Hãy lấy 5000 purine bị mất trong một ngày cho một tế bào người có $6{,}2 \times 10^{9}$ cặp, và $R = \qty{8.314}{J/(mol.K)}$.

## Những bước đầu tiên

::: exercise exr:dmg-in-a-week {level=1 kind=computation}
1. Không được sửa chữa thì trong một tuần một tế bào mất bao nhiêu purine?
2. Cứ bao nhiêu cặp thì việc này xảy ra một lần?
3. Trong tuần ấy, gen insulin với 1431 cặp của nó bị đánh trúng ở bao nhiêu trong một trăm tế bào?
4. Nếu không gì được sửa thì sau 80 năm phần nào của tất cả các purine đã mất?
:::

::: exercise exr:dmg-photon {level=1 kind=computation}
1. Một mol photon 300 nm có năng lượng bao nhiêu? Còn 500 nm?
2. *Một* photon 300 nm có năng lượng bao nhiêu, tính bằng jun?
3. Một liên kết giữa carbon và hydrogen giữ với 413 kJ/mol. Xét về năng lượng thì từ bước sóng nào trở đi một photon làm đứt được nó?
4. Một cái đèn phát ánh sáng 500 nm, và nó sáng gấp mười lần trước. Bây giờ nó có làm đứt được một liên kết giữa hai nguyên tử carbon không? Hãy nói vì sao.
:::

::: exercise exr:dmg-which-end {level=1 kind=context views=true}
Một mẩu DNA có hai mạch này:

| Mạch | Các chữ |
| --- | --- |
| trên | 5′-GCAUTGC-3′ |
| dưới | 3′-CGTGACG-5′ |

1. Chữ nào không thuộc về đây, và trước đó ở chỗ ấy là chữ nào?
2. Hãy vẽ mạch trên sau các bước "tách" và "cắt". Ghi đầu 5′ và đầu 3′ của cả hai mẩu.
3. Anh viết: "Polymerase đặt chữ mới lên đầu 5′ của mẩu bên phải." Sai ở đâu?
4. Cuối cùng ligase khép liên kết nào? Hãy nêu tên hai nguyên tử mà nó nối lại.
:::

::: exercise exr:dmg-name-the-damage {level=1 kind=computation views=true}
Hãy nhìn lại năm loại trong @fig:dmg-five-kinds. Một cái cân dành cho phân tử cân một mạch ngắn trước và sau. Lấy 1,008 cho H; 12,011 cho C; 14,007 cho N và 15,999 cho O.

1. Loại nào giữ nguyên khối lượng? Vì sao?
2. Khối lượng thay đổi bao nhiêu khi C thành U, và khi G nhận thêm một oxygen?
3. Một mạch đã mất 133,1 g/mol, và nó vẫn liền một mẩu. Điều gì đã xảy ra? (G là $\ce{C5H5N5O}$.)
4. Hai mẩu cộng lại nặng hơn mạch trước đó 18,0 g/mol. Đây là loại nào, và 18,0 ấy từ đâu ra?
:::

::: exercise exr:dmg-a-family-tree {level=1 kind=data views=true}
::: figure fig:dmg-problem-tree {fig=b3-05-problem-a-family-tree width=1}
Mười sáu tế bào của hàng cuối đã được thử, và năm tế bào trong đó đã thay đổi. Không ai nhìn các hàng phía trên. Tự đặt ra cho trang này.
:::

1. Trong @fig:dmg-problem-tree, các thay đổi có khả năng nhất đã đến ở những chỗ nào? Hãy nêu hàng và tế bào.
2. Có bao nhiêu thay đổi, và bao nhiêu tế bào đã thay đổi?
3. Cho xác suất thay đổi là 1/36 với mỗi tế bào mới. Hãy so sánh một thay đổi ở hàng bốn với bốn thay đổi riêng lẻ ở các tế bào từ 5 đến 8. Khả năng thứ nhất có xác suất lớn hơn bao nhiêu lần?
4. Một mẻ thứ hai có 8 tế bào đã thay đổi. Xác suất thay đổi của nó có lớn hơn của mẻ thứ nhất không?
:::

## Hai ý cùng một lúc

::: exercise exr:dmg-u-stays {level=2 kind=context views=true}
Trong một mẩu 5′-ACG-3′, chữ C đã thành một U, và enzyme dành cho U đã không đến.

1. Hãy vẽ cả hai mạch sau lần chép thứ nhất và sau lần thứ hai. Mỗi lần có bao nhiêu mạch kép?
2. Trong bao nhiêu mạch kép thì văn bản đã thay đổi?
3. Sau lần chép thứ nhất, enzyme dành cho U tìm thấy chữ U trong một mạch kép, và việc sửa chữa đi đến cùng. Chữ nào được điền vào? Văn bản cũ có trở lại không?
4. Cuối cùng đã xảy ra thay đổi nào của một *cặp*? Hãy so nó với thay đổi do oG gây ra.
:::

::: exercise exr:dmg-in-a-museum {level=2 kind=estimation}
Một khúc xương cổ còn ẩm nằm trong tầng hầm của một bảo tàng ở 10 °C. Với base C tự do, bài báo năm 2016 cho $\qty{1.6e-10}{s^{-1}}$ ở 25 °C.

1. Hãy lấy quy tắc "chậm hơn bốn lần cho mỗi mười độ". Ước tính hằng số tốc độ ở 10 °C.
2. Trong một trăm năm, phần nào của base C tự do sẽ thành U? Một năm có $\qty{3.16e7}{s}$.
3. Trong một mạch kép thì nhiều nhất là phần nào?
4. Bảo tàng muốn sưởi tầng hầm lên 20 °C. Bạn nói gì về C và U?
5. Hãy nêu hai điều có thể quan trọng với DNA này hơn là sự biến đổi của C.
:::

::: exercise exr:dmg-harder-to-mend {level=2 kind=context}
Tế bào đặt một nhóm methyl lên một số C của mình, phần lớn là ở nơi có một G theo sau. Nước biến một chữ như thế thành T.

1. Vì sao không enzyme nào sửa được điều này bằng cách cắt bỏ mọi T?
2. Còn lại điều gì để một enzyme có thể nhận ra? Nó phải đoán điều gì?
3. Một enzyme như thế lấy chữ T ra ở mọi cặp G và T. Khi nào thì đó là quyết định sai?
4. Hãy hình dung một văn bản đã mang những cái dấu như thế suốt hàng triệu năm, và thỉnh thoảng khâu sửa chữa bỏ sót một chỗ. Hai chữ cạnh nhau nào sẽ hiếm trong đó, và hai chữ cạnh nhau nào sẽ gặp thường hơn?
:::

::: exercise exr:dmg-read-the-slope {level=2 kind=data views=true}
Hãy đọc @fig:dmg-slide-temperature, hoặc dùng hình chuyển động.

1. Đọc các hệ số ở 0, 10, 50 và 60 °C, chính xác hết mức bạn có thể.
2. Sự biến đổi chậm đi bao nhiêu lần từ 10 xuống 0 °C? Còn từ 60 xuống 50 °C?
3. Enthalpy hoạt hoá thì ở đâu cũng như nhau. Vì sao hai hệ số không bằng nhau?
4. Tính $E_\mathrm{a}$ từ các giá trị của bạn ở 0 và 10 °C, như trong @lab:dmg-cold-and-warm.
:::

::: exercise exr:dmg-insulin-in-a-year {level=2 kind=computation}
Gen insulin có 1431 cặp. Nếu đếm cả hai mạch thì nó có 925 chữ C. Trong một mạch kép ở 37 °C, hằng số tốc độ của việc C thành U nhiều nhất là $\qty{3e-12}{s^{-1}}$.

1. Nếu không gì được sửa thì trong một năm nhiều nhất có bao nhiêu chữ C trong số này thành U?
2. Trung bình bạn chờ ít nhất bao lâu thì việc ấy xảy ra một lần?
3. Trong thời gian ấy, cũng gen này mất bao nhiêu purine?
4. Nếu không có khâu sửa chữa cho cả hai thứ, vì sao con số nhỏ hơn lại nguy hiểm hơn?
:::

::: exercise exr:dmg-price-of-a-patch {level=2 kind=computation}
Một polymerase tách một triphosphate thành một phosphate và một diphosphate, rồi diphosphate cũng bị tách tiếp. Hãy tính đó là hai liên kết phosphate cho mỗi chữ. Ligase cũng trả hai liên kết cho một mối nối.

1. Thay một chữ thì tốn bao nhiêu? Còn một miếng vá 30 chữ?
2. Tính cho mỗi chỗ bị tổn thương thì đó là bao nhiêu, nếu một miếng vá sửa một khối hai T?
3. Một tế bào sửa 5000 chữ bị mất trong một ngày bằng cách ngắn. Trong một năm đó là bao nhiêu liên kết?
4. Chép toàn bộ văn bản $6{,}2 \times 10^{9}$ cặp thì tốn hai liên kết cho mỗi chữ mới. Hãy so sánh.
:::

::: exercise exr:dmg-wrong-arrows {level=2 kind=context views=true}
Ba học sinh vẽ các bước của @fig:dmg-off-falls bằng các mũi tên cong.

- *Lan* vẽ mũi tên đầu tiên từ proton đến N7.
- *Tom* vẽ một mũi tên từ N9 đến giữa liên kết C1′ với N9, khi base rời đi.
- *Mai* vẽ một mũi tên từ dấu cộng của đường đến oxygen của nước.

1. Một mũi tên cong thay cho điều gì, và nó phải bắt đầu ở đâu?
2. Hãy sửa từng mũi tên trong ba mũi tên. Vẽ lại theo cách của bạn.
3. Có người vẽ base lúc rời đi với một dấu trừ trên N9 và không có hydrogen trên N7. Khi nào thì điều đó đúng, và vì sao đó là cách chậm hơn?
:::

## Cho một buổi tối dài

::: exercise exr:dmg-whole-strands {level=3 kind=derivation}
Mỗi chỗ của một mạch có thể đứt với hằng số tốc độ $k$, và không chỗ nào biết gì về chỗ khác. Ở thời điểm 0, mọi mạch còn nguyên và có $n$ chỗ.

1. Hãy chứng tỏ rằng phần các mạch còn nguyên ở thời điểm $t$ là $\mathrm{e}^{-nkt}$.
2. Hãy chứng tỏ rằng chu kì bán huỷ của một mạch nguyên là $\ln 2/(nk)$.
3. Trong xương của moa, các mẩu 242 cặp có chu kì bán huỷ 521 năm. Tìm $k$ cho một chỗ.
4. Sau một thời gian $t$ mà $kt$ còn nhỏ, trung bình có bao nhiêu chỗ nằm giữa hai vết đứt?
:::

::: exercise exr:dmg-why-short {level=3 kind=estimation}
Hãy dùng @exr:dmg-whole-strands với $k = 5{,}5 \times 10^{-6}$ cho một chỗ và một năm, như trong xương của moa. Những khúc xương ấy nằm trong đất có nhiệt độ trung bình 13,1 °C [@allentoft2012].

1. Sau 1000 năm và sau 10 000 năm, các mẩu dài trung bình bao nhiêu?
2. DNA cổ nhất đọc được tính đến năm 2022 đã nằm hai triệu năm ở phía bắc Greenland. Các tác giả tính với −17 °C [@kjaer2022]. Với $E_\mathrm{a} = \qty{127}{kJ/mol}$, sự phân huỷ chậm hơn ở 13,1 °C bao nhiêu lần?
3. Khi ấy, sau hai triệu năm các mẩu dài bao nhiêu? Phần nào của các mẩu 100 cặp còn nguyên, và của các mẩu 1000 cặp?
4. Ở 13,1 °C thì chúng đã ra sao?
5. Hãy nêu bước yếu nhất của ước tính này.
:::

::: exercise exr:dmg-variance-is-mean {level=3 kind=derivation}
Trong câu chuyện một, mỗi tế bào trong $N$ tế bào của hàng cuối tự thay đổi với xác suất $p$.

1. Với một tế bào, cho $x$ bằng 1 nếu nó thay đổi và bằng 0 nếu không. Tìm trung bình và phương sai của $x$.
2. Hãy chứng tỏ rằng số tế bào thay đổi có trung bình $Np$ và phương sai $Np(1-p)$.
3. Khi nào hai giá trị ấy gần bằng nhau? Tính cả hai cho trò B của các con xúc xắc, với $N = 16$ và $p = 1/9$.
4. Giả thiết nào không còn đúng khi các tế bào của một gia đình cùng thay đổi? Điều đó làm gì với phương sai?
:::

::: exercise exr:dmg-without-a-phage {level=3 kind=context}
Bạn muốn phân biệt "trước phép thử" với "lúc thử" bằng một cách khác cách của Luria và Delbrück. Chỉ làm việc trên giấy: một mẻ là một cây tế bào, và một phép thử tô màu những tế bào đã thay đổi.

1. Mỗi mẻ được chia thành hai nửa bằng nhau trước phép thử, và cả hai nửa đều được thử. Hai câu chuyện nói gì về hai con số?
2. Bây giờ bạn được phép thử một tế bào con của mỗi tế bào, và giữ tế bào chị em của nó lại mà không thử. Làm sao bạn tìm ra một tế bào đã thay đổi mà chưa bao giờ gặp phép thử?
3. Với cả hai phương án, hãy nói kết quả nào sẽ chống lại ý rằng thay đổi đến trước phép thử.
4. Phương án nào cần ít mẻ hơn? Hãy nêu một lí do.
:::
