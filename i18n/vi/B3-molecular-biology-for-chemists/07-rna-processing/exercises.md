---
title: Bài tập
source: content/B3-molecular-biology-for-chemists/07-rna-processing/exercises.md
source_hash: b42d0dba
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi gen, dải và cốc không có nguồn đều được đặt ra cho trang này. Gen insulin là gen của cuốn sách này, với 1431 chữ trong bản chép, và các mảnh của nó nằm ở @sec:rnp-five-pieces.

## Những bước đầu tiên

::: exercise exr:rnp-lengths-of-the-pieces {level=1 kind=computation}
Bản chép của một gen có 2400 chữ. Các exon của nó là các chữ từ 1 đến 150, từ 401 đến 620 và từ 1501 đến 2400.

1. Hai intron dài bao nhiêu?
2. Lời nhắn dài bao nhiêu?
3. Bao nhiêu phần trăm của bản chép bị vứt đi?
4. Văn bản cho protein bắt đầu ở chữ 420 của bản chép. Nó bắt đầu ở chữ thứ mấy của lời nhắn?
:::

::: exercise exr:rnp-both-borders {level=1 kind=context views=true}
Đây là một gen ngắn và lời nhắn của nó.

- gen: 5′-CCATGGCAGGTAAGTCTAACTTTCAGGATTAA-3′
- lời nhắn: 5′-CCAUGGCAGGAUUAA-3′

1. Intron có bao nhiêu chữ? Bạn có thể tìm ra mà không cần tìm một ranh giới nào.
2. Hãy tìm intron bằng quy tắc GT và AG.
3. Có bao nhiêu cặp ranh giới khác cho cùng một lời nhắn?
4. Hãy vẽ điều bạn sẽ thấy nếu lời nhắn nằm trên đúng mạch của gen này, như trong @fig:rnp-loops. Đó phải là mạch nào?
:::

::: exercise exr:rnp-four-free-exons {level=1 kind=computation}
Một gen có sáu exon. Exon đầu và exon cuối luôn ở lại. Bốn exon ở giữa có thể ở lại hoặc ra đi.

1. Có thể có bao nhiêu lời nhắn?
2. Bao nhiêu trong số đó có đúng hai trong bốn exon ấy?
3. Bây giờ exon 3 và exon 4 không bao giờ cùng ở lại. Còn bao nhiêu lời nhắn?
4. Có nhiều nhất bao nhiêu protein, và vì sao có thể có ít hơn?
:::

::: exercise exr:rnp-which-end {level=1 kind=context views=true}
Một sinh viên đã vẽ một cái thòng lọng và viết năm dòng bên cạnh.

- a: Chữ đầu tiên của intron được giữ ở chữ A của điểm nhánh.
- b: Liên kết đi từ 5′ của chữ đầu tiên đến 3′ của chữ A.
- c: Chỗ kết thúc của đuôi là một nhóm 3′-OH tự do.
- d: Cái vòng là phần dài, và cái đuôi là phần ngắn.
- e: Đường của chữ A giữ ba phosphate.

1. Dòng nào sai, và nó phải nói gì?
2. Hãy vẽ chữ A với đường của nó và ba phosphate. Viết 2′, 3′ và 5′ vào đúng chỗ.
3. Một cái thòng lọng có bao nhiêu đầu tự do?
4. Một enzyme ăn RNA từ các đầu 5′ tự do. Nó làm gì với một cái thòng lọng?
:::

## Hai ý cùng một lúc

::: exercise exr:rnp-loops-and-introns {level=2 kind=context views=true}
::: figure fig:rnp-problem-loops {fig=b3-07-problem-a-loop-too-many width=1}
Một lời nhắn nằm trên một mạch của một gen. Đặt ra cho trang này.
:::

1. Bạn thấy bao nhiêu intron trong @fig:rnp-problem-loops? Đó là những vòng nào?
2. Lời nhắn có ít nhất bao nhiêu exon?
3. Vòng b nằm ở phía bên kia. Nó có nghĩa gì?
4. Mẩu DNA đến từ một người khác với người cho lời nhắn. Hãy nêu một lí do đơn giản cho vòng b.
5. Trong một bức hình như thế, bạn có thấy một intron 20 chữ không? Một chữ trong mạch kép chiếm khoảng 0,3 nm, và một bức hình không cho thấy gì nhỏ hơn khoảng 10 nm.
:::

::: exercise exr:rnp-three-introns {level=2 kind=computation}
Một bản chép có 5000 chữ và ba intron với 300, 1200 và 2100 chữ. Chỉ đếm những phosphate giữ hai đường lại với nhau.

1. Trước sự cắt nối có bao nhiêu?
2. Sau đó, trong lời nhắn và trong mỗi thòng lọng có bao nhiêu? Hãy khép sổ sách lại.
3. Còn lại bao nhiêu khi ba điểm nhánh đã bị mở bằng nước?
4. Còn lại bao nhiêu khi các intron đã bị cắt thành từng chữ, còn lời nhắn thì lành lặn?
:::

::: exercise exr:rnp-seam-one-letter-off {level=2 kind=context views=true}
Trong lời nhắn của insulin, các từ quanh mối nối thứ hai là GAG GAC CUG CAG G|UG GGG CAG GUG. Vạch đứng cho thấy mối nối.

1. Bây giờ nhát cắt đến *sớm* một chữ, và chữ G cuối của exon 2 đi theo intron. Hãy viết các chữ và đánh dấu các từ mới.
2. Bây giờ lời nhắn có bao nhiêu chữ?
3. Trong một lần trượt tay khác, cỗ máy lấy ranh giới cuối muộn ba chữ, và UGG ở đoạn đầu exon 3 bị mất. Hãy viết lại các từ. Bao nhiêu từ đã mất, và bao nhiêu từ là mới?
4. Hãy vẽ ba hàng, hàng này dưới hàng kia. Trong hai lần trượt tay ấy, bạn thà có lần nào trong một protein, và vì sao?
:::

::: exercise exr:rnp-gt-by-chance {level=2 kind=computation}
Gen insulin có 456 chữ G, 259 chữ T, 247 chữ A và 469 chữ C.

1. Ở @ex:rnp-gt-and-ag chúng ta chờ đợi 89 lần GT, với bốn chữ ngang nhau. Bạn chờ đợi bao nhiêu với các con số thật?
2. Gen có 70 lần GT. Một số đếm $N$ do ngẫu nhiên thì dao động khoảng $\sqrt{N}$. Con số 70 có đáng ngạc nhiên không?
3. Một dấu hiệu phải có bao nhiêu chữ để nó đứng trong gen này ít hơn một lần do ngẫu nhiên? Hãy lấy bốn chữ ngang nhau.
4. Còn với cả một bộ gen, có $3{,}055 \times 10^{9}$ cặp, khi tính cả hai mạch, thì phải có bao nhiêu chữ?
:::

::: exercise exr:rnp-no-oxygen-at-two {level=2 kind=context}
Một nhà hoá học làm ra một RNA ngắn có một intron. Ở chữ A của điểm nhánh, đường có H ở carbon 2′ thay cho OH, như trong DNA. Mọi thứ khác vẫn như trước.

1. Bước nào dừng lại, và vì sao?
2. Bước kia có còn chạy không? Hãy nói vì sao có hoặc vì sao không.
3. Ở một RNA thứ hai, H nằm ở chữ cuối của exon 1, còn chữ A thì bình thường. Hai bước cần những nguyên tử nào của chữ này? Bạn chờ đợi điều gì?
4. Trong một cái cốc thật với RNA thứ nhất, người ta vẫn tìm thấy một ít lời nhắn. Hãy nêu hai lí do mà người ta phải kiểm tra.
:::

::: exercise exr:rnp-ten-long-introns {level=2 kind=computation}
Một gen có mười intron, mỗi intron 6000 chữ, và các exon có 2000 chữ tất cả.

1. Bao nhiêu phần của bản chép đến được lời nhắn?
2. Intron dài nhất của ruồi có 3,6 triệu chữ, và cỗ máy chép cần ba ngày cho gen ấy. Mỗi giây nó gắn thêm bao nhiêu chữ?
3. Với tốc độ này, việc chép gen có mười intron của chúng ta mất bao lâu? Còn việc chép gen insulin?
4. Các intron được lấy ra trong lúc bản chép còn đang mọc. Tế bào sẽ mất gì nếu nó đợi đến khi chép xong?
:::

::: exercise exr:rnp-two-bands {level=2 kind=data}
Một RNA 900 chữ có một intron 413 chữ tự cắt mình ra. Mọi chữ của nó mang cùng một lượng nhỏ chất đánh dấu. Các mảnh được tách theo độ dài, và người ta lấy số đếm của mỗi dải. (Hãy bỏ qua chữ G rời mà intron mang theo.)

| Dải, chữ | Số đếm lúc đầu | Số đếm về sau |
| ---: | ---: | ---: |
| 900 | 7200 | 3600 |
| 487 | 0 | 1948 |
| 413 | 0 | 1239 |

1. Các dải ở 487 và 413 chữ là gì?
2. Số đếm nói có bao nhiêu *chữ* trong một dải. Hãy tính những con số tỉ lệ với số *phân tử*.
3. Bao nhiêu phần của RNA đã được cắt nối?
4. Sổ sách có khớp không, theo chữ và theo phân tử? Chuyện gì có thể đã xảy ra với một số intron?
5. Có người chỉ nhìn số đếm và nói: "Chưa đến một phần ba RNA đã được cắt nối, vì 1948 nhỏ hơn một phần ba của 7200." Sai ở đâu?
:::

## Cho một buổi tối dài

::: exercise exr:rnp-any-number-of-introns {level=3 kind=derivation}
Một bản chép có $L$ chữ và $k$ intron với các độ dài $n_1, n_2, \dots, n_k$. Hãy đếm những phosphate giữ hai đường lại với nhau.

1. Có bao nhiêu trong bản chép, trong lời nhắn và trong một cái thòng lọng?
2. Hãy chứng tỏ rằng tổng sau sự cắt nối là $L - 1$, với mọi $k$.
3. Thứ tự ra đi của các intron có quan trọng không?
4. Tổng là bao nhiêu khi tất cả $k$ điểm nhánh đã bị mở bằng nước?
5. Một intron như intron năm 1982 nhận một chữ G rời vào phía trước của nó và không tạo điểm nhánh. Hãy chứng tỏ rằng sổ sách này cũng khớp. Bạn phải đếm gì ở vế trái?
:::

::: exercise exr:rnp-price-of-letters {level=3 kind=estimation}
Để đặt một chữ vào một chuỗi RNA, tế bào tốn hai liên kết phosphate giàu năng lượng, nếu các chữ của những chuỗi cũ được dùng lại. Để đặt một amino acid vào một protein thì tốn bốn.

1. 966 chữ bị vứt đi cho một lời nhắn của insulin tốn bao nhiêu?
2. Một chuỗi 110 amino acid tốn bao nhiêu?
3. Một lời nhắn được đọc 1000 lần. Giá của các intron lớn bao nhiêu, so với giá của protein?
4. Gen người trung bình có các intron với 60 000 chữ tất cả. Hãy lấy một protein 430 amino acid. Một lời nhắn phải được đọc bao nhiêu lần để các intron tốn ít hơn một phần mười của protein?
5. Bạn chờ đợi những tế bào nào có ít intron: những tế bào phải lớn nhanh và làm nhiều lời nhắn sống ngắn, hay những tế bào khác? Ước tính của bạn bỏ ra ngoài điều gì?
:::

::: exercise exr:rnp-no-border-by-chance {level=3 kind=estimation}
Một chữ chắc chắn trong một dấu hiệu làm nó hiếm đi bốn lần. Ta nói rằng nó có 2 bit, vì $4 = 2^{2}$. Một dấu hiệu có $b$ bit thì đứng do ngẫu nhiên ở một chỗ trong $2^{b}$ chỗ.

1. Một dấu hiệu phải có bao nhiêu bit để nó đứng ít hơn một lần do ngẫu nhiên trong một bản chép 62 000 chữ?
2. Còn để điều đó chỉ xảy ra ở một gen trong 100?
3. GU và AG mỗi thứ có bao nhiêu bit? Một trong hai có đủ không?
4. Một chữ đúng trong một nửa số trường hợp, với các chữ khác thường gặp như nhau, có 0,2 bit. Vì sao một ranh giới làm từ nhiều chữ như thế thì yếu, nhưng không vô ích?
5. Một cỗ máy đòi ba dấu hiệu theo đúng thứ tự: một ranh giới thứ nhất với 8 bit, một điểm nhánh với 4 bit, và một ranh giới cuối cùng với đoạn C và T của nó, 9 bit. Hãy so tổng với phần 1 và phần 2. Vì sao cái tổng ấy nói quá ít về chuyện cỗ máy sai bao nhiêu lần?
:::

::: exercise exr:rnp-show-no-protein {level=3 kind=context}
Bạn có một RNA tự cắt mình, và một đồng nghiệp nói: "Trong cốc của bạn có một dấu vết enzyme, và bạn đã không tìm ra nó." Chỉ nghĩ trên giấy thôi.

1. Trong cốc có $10^{12}$ phân tử RNA, và một phép thử protein thấy được từ $\qty{1}{ng}$ trở lên. Enzyme ấy có 50 000 g/mol. Bao nhiêu phân tử của nó có thể ẩn nấp?
2. Một nửa RNA được cắt nối trong một giờ. Mỗi enzyme ẩn nấp phải cắt bao nhiêu intron trong giờ ấy? Con số này có bác bỏ được người đồng nghiệp không?
3. Bạn pha loãng cốc mười lần, với cùng loại nước và cùng các ion. Điều gì xảy ra với *thời gian* cho một nửa nếu một enzyme rời phải tìm ra từng RNA trước đã? Và điều gì xảy ra nếu mỗi RNA tự cắt mình?
4. Hãy nêu hai phép thử nữa làm cho lập luận về dấu vết mất chỗ đứng. Bạn thấy phép thử nào mạnh nhất?
:::
