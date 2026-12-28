---
title: Bài tập
source: content/M1-polymer-chemistry/04-joining-by-steps/exercises.md
source_hash: aec04407
translator: agent:vi-2026-12
reviewed_by: ""
---

Nếu đề bài không nói khác đi thì hai loại đầu có số lượng bằng nhau, không có vòng nào hình thành, và một "đơn vị" là một monomer ở trong mạch. Khối lượng mol tính bằng g/mol: nước 18,015; ethane-1,2-diol 62,07; terephthalic acid 166,13; hexanedioic acid 146,14; butane-1,4-diamine 88,15; ethanoic acid 60,05. Khối lượng trung bình của một đơn vị là 113,16 với nylon 6,6; 96,09 với PET và 91,07 với PEF. Mọi việc ở đây đều làm trên giấy. Không bài nào hỏi cách làm ra một polymer.

## Những bước đầu tiên {#sec:stg-short-ones}

::: exercise exr:stg-length-from-p {level=1 kind=computation}
Tính độ dài trung bình với các độ chuyển hoá 0,970; 0,985 và 0,9975. Mỗi lần, từ 1000 đơn vị còn lại bao nhiêu mạch? Trung bình số của một PET có độ chuyển hoá cuối cùng ấy là bao nhiêu?
:::

::: exercise exr:stg-crowd-at-80 {level=1 kind=data}
**Đếm các mạch.** @fig:stg-problem-crowd-at-80 cho thấy một đám đông các đơn vị. Hãy đếm các đơn vị và các mạch. Tính số liên kết nối, độ chuyển hoá và độ dài trung bình. Độ dài nào bạn gặp nhiều nhất, và mạch dài nhất dài bao nhiêu? Trong ba con số ấy, bạn sẽ nói con số nào cho một người hỏi "các mạch dài bao nhiêu"?
:::

::: figure fig:stg-problem-crowd-at-80 {fig=m1-04-problem-crowd-at-80 width=1}
Mỗi ô vuông là một đơn vị, và các ô liền nhau trong một hàng thì đã nối với nhau. Một chương trình đã làm ra đám đông này bằng cách bốc thăm. Mô phỏng.
:::

::: exercise exr:stg-unit-from-two {level=1 kind=derivation views=true}
Butane-1,4-diamine là $\ce{H2N(CH2)4NH2}$, và hexanedioic acid là $\ce{HOOC(CH2)4COOH}$. Hãy vẽ cả hai phân tử. Rồi vẽ một đoạn mạch có ba liên kết nối, và đánh dấu các nguyên tử đã rời đi thành nước. Sau cùng, vẽ mắt xích giữa hai dấu ngoặc. Khối lượng mol của nó là bao nhiêu, và $M_0$ là bao nhiêu? Tên của loại nylon này có hai con số. Đó là những số nào?
:::

::: exercise exr:stg-water-of-a-kilogram {level=1 kind=computation}
Bao nhiêu gam nước rời đi trong lúc 1 kg nylon của @exr:stg-unit-from-two hình thành? Bao nhiêu gam monomer đi vào? Con số nào của bạn thay đổi khi các mạch dài hơn 100 đơn vị, và thay đổi nhiều nhất là bao nhiêu?
:::

## Mỗi bài hai ý {#sec:stg-two-ideas}

::: exercise exr:stg-slip-and-conversion {level=2 kind=computation}
Một công thức có $s = 0{,}98$. Tính độ dài trung bình ở 98; 99; 99,5 và 100 phần trăm số đầu của loại thiếu. Làm lại với $s = 0{,}99$. Một nhà hoá học đang ở $p = 0{,}98$ và $s = 0{,}98$, và cô có thể làm tốt hơn một thứ: độ chuyển hoá lên 0,995, hoặc độ cân đối lên 0,99. Thứ nào đáng giá hơn? Lời khuyên của bạn có vẫn như thế không, nếu cô đang ở $p = 0{,}995$ và có thể lên 0,9975?
:::

::: exercise exr:stg-two-recipes {level=2 kind=data views=true}
**Mẻ nào cân đối hơn?** @fig:stg-problem-two-recipes cho thấy độ dài trung bình của hai mẻ theo thời gian. Các con số do chúng tôi đặt ra. Đọc ba điểm trên mỗi đường cong và lập một bảng. Mẻ nào có các đầu bằng nhau, và bạn nhìn ra điều đó bằng cách nào? Ước lượng cái trần của mẻ kia, và từ đó tính độ cân đối của nó. Rồi vẽ cả hai mẻ thành số đầu tự do cho 100 đơn vị theo thời gian, trên một thang logarit nếu bạn có. Mẻ nào bạn sẽ dừng sau 6 giờ, và mẻ nào sau 24 giờ?
:::

::: figure fig:stg-problem-two-recipes {fig=m1-04-problem-two-recipes width=1}
Độ dài trung bình của hai mẻ, G và H, theo thời gian. Các con số do chúng tôi đặt ra, tính từ hai định luật tốc độ.
:::

::: exercise exr:stg-a-stopper {level=2 kind=computation}
Một loại nylon phải có trung bình 80 đơn vị và giữ nguyên như thế. Theo phép đếm, cần bao nhiêu vị khách có một đầu cho 1000 đơn vị, khi phản ứng đi đến cùng? Vị khách là ethanoic acid. Bao nhiêu gam chất này ứng với 1 kg đơn vị? Có người quên rằng các monomer đã có sẵn 0,4 phần trăm một phân tử chỉ có một đầu. Khi ấy độ dài trung bình là bao nhiêu? Đây là một phép đếm trên giấy chứ không phải một công thức điều chế.
:::

::: exercise exr:stg-length-that-stops {level=2 kind=derivation}
Trong một bình kín, độ dài trung bình của một polyamide dừng ở 12 đơn vị. $K$ của một liên kết nối là bao nhiêu? Bây giờ bình đã có nước ngay từ đầu, một phân tử cho mỗi đơn vị. Hãy suy ra phương trình cho $p$, và tính độ dài trung bình mới. Thử phương trình của bạn với $w_0 = 0$.
:::

::: exercise exr:stg-name-the-moves {level=2 kind=derivation}
**Gọi tên các nước đi.** Hãy nhìn @fig:stg-two-diol-ends. Một base đã lấy một proton khỏi đầu alcohol của mạch bên phải, và bây giờ đầu ấy tấn công. Hãy dùng các từ của Tập O2, Chương 5: nước đi nào đến trước, và ở nguyên tử nào? Nước đi nào đến sau, và cái gì rời đi? Vẽ hai bước ấy với các mũi tên, và viết R cho phần còn lại của mỗi mạch. Ở bước thứ hai còn cái gì khác có thể rời đi? Khi ấy bạn sẽ thấy gì?
:::

::: exercise exr:stg-twice-the-time {level=2 kind=computation}
Một mẻ bắt đầu với các phân tử đơn lẻ và theo đường thẳng của @eq:stg-line. Sau 3 giờ độ dài trung bình là 40. Sau 6 giờ nó dài bao nhiêu? Khi nào nó là 200? Trong 1000 đầu, bao nhiêu đầu phản ứng trong 3 giờ đầu, và bao nhiêu trong 3 giờ tiếp theo? Một người mua nói: "Nửa sau của thời gian là phí phạm, vì hầu như chẳng có gì phản ứng." Hãy trả lời bằng hai câu.
:::

::: exercise exr:stg-another-catalyst {level=2 kind=data}
Các tác giả của dữ liệu trong bài thực hành còn dùng một chất xúc tác thứ hai. Ở 205 °C, các mẫu của nó có 7414, 9619, 11 664, 12 376 và 12 737 g/mol sau 0; 1; 2; 3,5 và 5 giờ [@kasmi2017]. Tính số đơn vị và số liên kết nối còn thiếu cho 1000 đơn vị. So sánh với cột của @lab:stg-from-conversion-to-chain: mẻ nào có mạch dài hơn lúc đầu, và mẻ nào lúc cuối? Mẻ nào đã khép thêm nhiều liên kết nối hơn trong năm giờ? Từ những con số này bạn có nói được chất xúc tác nào tốt hơn không?
:::

## Những con đường dài hơn {#sec:stg-longer-ones}

::: exercise exr:stg-two-sorts {level=3 kind=derivation}
Hai monomer, mỗi monomer có hai đầu. Có $n_\mathrm{A}$ phân tử có đầu acid và $n_\mathrm{B} > n_\mathrm{A}$ phân tử có đầu amine. Hãy suy ra độ dài trung bình mà *không* đếm các đầu: đếm các mẩu và các liên kết nối, như trong @der:stg-count-the-molecules. Chứng tỏ rằng kết quả của bạn là @eq:stg-balance. Rồi chứng tỏ rằng với $p = 1$, mỗi mạch có số phân tử amine nhiều hơn số phân tử acid đúng một. Cuối cùng, chứng minh rằng một hỗn hợp có $s < 1$ luôn cho mạch ngắn hơn một hỗn hợp có $s = 1$ ở cùng $p$.
:::

::: exercise exr:stg-vacuum-and-thin {level=3 kind=context}
Một nhà máy làm polyester muốn có 150 đơn vị, và các đầu của nó có $K = 4$. Trong 1 kg nhựa nóng chảy được phép còn bao nhiêu miligam nước? Một đơn vị có 96,09 g/mol. Nước phải đi đến bề mặt. Trong một lớp dày gấp đôi, nó cần thời gian gấp bốn. Điều này nghĩa là gì với một cái bồn sâu 2 m, so với một màng dày 1 mm? Hãy giải thích cho người trả tiền xây nhà máy vì sao phần cuối có một cái bơm, vì sao nó có những cái đĩa lớn quay và kéo theo các màng nhựa nóng chảy, và vì sao ở phần đầu không có cả hai thứ ấy. Điều gì sẽ thay đổi nếu $K$ là 400?
:::

::: exercise exr:stg-ends-in-a-jacket {level=3 kind=estimation}
Một chiếc áo khoác nỉ có khoảng 400 g PET. Lấy trung bình số là 19 200 g/mol. Đó là bao nhiêu mạch, và bao nhiêu đầu? Trong áo có bao nhiêu liên kết nối? Một đơn vị thêm khoảng 0,5 nm vào một mạch kéo thẳng. Nếu bạn đặt tất cả các mạch thành một hàng thì hàng ấy dài bao nhiêu? Hãy so sánh với đường từ Trái Đất đến Mặt Trời, $1{,}5\times10^{11}$ m. Khi giặt, vài mạch bị đứt. Bao nhiêu liên kết nối trong áo phải mở ra thì độ dài trung bình còn một nửa, và đó là phần nào của mọi liên kết nối?
:::

::: exercise exr:stg-old-bottles {level=3 kind=data views=true}
Chai cũ quay về, và PET của chúng có trung bình 200 đơn vị. Một cách dùng lại chúng bắt đầu với ethane-1,2-diol. Mỗi phân tử diol có thể mở một liên kết ester và ngồi vào một trong hai đầu mới. Tính độ dài trung bình sau 5, 10, 20 và 50 phân tử diol cho mỗi 1000 đơn vị, và coi diol là một đơn vị. Lập một bảng, và vẽ độ dài, rồi vẽ cả số mạch cho 1000 đơn vị, theo lượng diol. Hình nào trong hai hình là một đường thẳng? Nhà máy có thể trở lại 200 đơn vị bằng cách nào, và cái gì phải rời đi? Vì sao con đường đi qua các mạch ngắn lại làm cho việc làm sạch nhựa nóng chảy dễ hơn? Đây là một phép đếm chứ không phải một công thức điều chế.
:::

::: exercise exr:stg-why-the-salt {level=3 kind=context}
Một nhà máy năm 1938 có hai con đường đến nylon 6,6. Ở con đường thứ nhất, nó cân hai monomer, và mỗi lần cân có thể sai 0,5 phần trăm. Ở con đường thứ hai, nó làm ra muối và làm sạch muối bằng cách kết tinh. Độ cân đối tệ nhất của con đường thứ nhất là bao nhiêu, và mạch dài nhất mà nó cho phép là bao nhiêu? Trung bình ở $p = 0{,}995$ là bao nhiêu? Ở con đường thứ hai, một ít diamine bay vào không khí trong lúc muối được đun nóng. Điều đó làm gì với sự cân đối, và nhà máy có thể nhìn ra nó ở các đầu mạch của sản phẩm như thế nào? Carothers không sống đến ngày được thấy nhà máy. Hãy viết cho ông năm câu nói vì sao dùng muối là một ý hay.
:::
