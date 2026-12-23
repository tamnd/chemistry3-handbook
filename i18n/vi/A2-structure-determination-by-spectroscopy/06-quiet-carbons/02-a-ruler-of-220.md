---
title: Cây thước dài 220
source: content/A2-structure-determination-by-spectroscopy/06-quiet-carbons/02-a-ruler-of-220.md
source_hash: fe61510d
translator: agent:vi-2026-12
reviewed_by: ""
---

Mọi hạt nhân $\ce{^{13}C}$ đều giống nhau. Vậy vì sao chúng không cùng trả lời ở một tần số? Nếu cùng, thì phổ chỉ có một vạch cho toàn bộ hoá học, và chúng ta có thể dừng ở đây.

## Phần triệu {#sec:cnm-millionths}

Lí do là các electron. Chúng chạy quanh hạt nhân và làm yếu đi từ trường đến được hạt nhân. Nơi nào có nhiều electron, hạt nhân cảm thấy nam châm yếu đi một chút, và nơi nào có láng giềng như oxygen kéo bớt electron đi, nó cảm thấy mạnh hơn một chút. Chuyện này xảy ra thế nào là vụ án của Chương 7. Ở đây chỉ cần một điều: *chỗ của một vạch tuỳ vào những gì ở quanh nguyên tử*.

Hiệu ứng này rất nhỏ. Ở 9,40 T, hạt nhân carbon của gần như mọi phân tử trả lời trong khoảng từ 100,600 đến 100,622 MHz. Viết những số như vậy thật phiền. Chúng còn có một điểm dở hơn. Trong một nam châm khác, với từ trường khác, mọi số đều khác, và hai phòng thí nghiệm không so được danh sách của nhau. Vì vậy các nhà hoá học làm hai việc. Họ đo từ một vạch cố định, và họ chia cho tần số của vạch ấy.

::: definition def:cnm-chemical-shift (Độ chuyển dịch hoá học) {lean="none: một định nghĩa, không có gì để chứng minh"}
Một hạt nhân trả lời ở tần số $\nu$, còn các hạt nhân của một chất đã thoả thuận, chất chuẩn, trả lời ở $\nu_\mathrm{ref}$. **Độ chuyển dịch hoá học** của hạt nhân là
$$ \delta = 10^6 \, \frac{\nu - \nu_\mathrm{ref}}{\nu_\mathrm{ref}}. $$ {#eq:cnm-shift}
Đó là một số không có đơn vị. Chúng ta viết ppm ở sau, nghĩa là phần triệu.
:::

Ở đây ppm là một phần triệu của một *tần số*. Nó không liên quan gì đến lượng chất trong dung dịch, nơi người ta cũng dùng ba chữ cái này.

::: example ex:cnm-millionths (Một phần triệu đáng giá bao nhiêu)
*Câu hỏi.* Với carbon ở 9,40 T, 1 ppm bằng bao nhiêu héc? Và cây thước từ 0 đến 220 ppm rộng bao nhiêu?

*Cách làm.* Một phần triệu của 100,6 MHz là 100,6 Hz. Và 220 lần như vậy là $220 \times \qty{100.6}{Hz} = \qty{22.1}{kHz}$.

*Một nam châm khác.* Các bản ghi của BMRB trong chương này được đo ở 11,7 T, nơi carbon trả lời gần 125,7 MHz. Ở đó 1 ppm là 125,7 Hz.

*Một cặp vạch.* 1,4-Dimethylbenzene có vạch ở 134,70 và 128,92 ppm. Chúng cách nhau 5,78 ppm: 581 Hz trong nam châm thứ nhất và 727 Hz trong nam châm thứ hai. Khoảng cách tính bằng héc đã tăng theo từ trường. Độ chuyển dịch thì không (@fig:cnm-two-magnets).
:::

::: figure fig:cnm-two-magnets {fig=a2-06-ppm-on-two-magnets width=1}
Cùng ba vạch trên hai nam châm. Phía trên tính bằng kilôhéc kể từ chất chuẩn: nam châm mạnh hơn kéo các vạch ra xa nhau. Phía dưới tính bằng ppm: hai danh sách như nhau. Độ chuyển dịch là số đo: bản ghi 834 của BMRB, do Francisca Jofre, Mark Anderson và John Markley làm, trong CDCl₃; chúng tôi vẽ lại các vạch từ danh sách.
:::

Cây thước 220 ppm là dài. Hầu như không vạch nào rộng hơn vài héc, nên hàng nghìn vạch xếp cạnh nhau vẫn vừa. Với proton, cây thước chỉ dài khoảng 15 ppm [@wikipediacarbonnmr2026]. Đây là món quà thứ hai của carbon: các vạch của nó ít khi nằm chồng lên nhau.

## Ai đứng ở số 0? {#sec:cnm-zero}

Chất chuẩn phải cho một vạch mạnh, ở xa các vạch khác. Các nhà hoá học chọn tetramethylsilane, $\ce{Si(CH3)4}$, gọi tắt là TMS. Bốn nhóm $\ce{CH3}$ của nó giống nhau, nên nó cho một vạch. Silicon không kéo electron của carbon, nên vạch này đứng bên phải gần như mọi vạch khác. Theo thoả thuận, nó có độ chuyển dịch bằng 0 [@wikipediacarbonnmr2026]. Theo một thói quen cũ, cây thước chạy từ phải sang trái: số 0 ở đầu bên phải, 220 ở đầu bên trái. "Độ chuyển dịch lớn hơn" nghĩa là "xa hơn về bên trái".

Nhiều phòng thí nghiệm bỏ TMS đi và dùng một vạch đằng nào cũng có sẵn. Mẫu được hoà tan, và dung môi cũng có nguyên tử carbon. Trong chương này, dung môi gần như luôn là $\ce{CDCl3}$. Đó là chloroform có hydrogen nặng, và bạn sẽ gặp nó trong mọi phòng thí nghiệm hữu cơ. Nó độc khi hít phải, có thể gây buồn ngủ, và bị nghi là gây ung thư [@pubchem2026]. Vì vậy những người đã được đào tạo làm việc với nó trong tủ hút. Carbon của nó đứng ở 77,0 ppm, hoặc ở 77,2 ppm nếu phòng thí nghiệm dùng bảng kia trong hai bảng thông dụng. Và nó không cho một vạch mà cho ba vạch sát nhau (@fig:cnm-reference). Ba vạch ấy do hydrogen nặng gây ra, láng giềng duy nhất trong chương này mà máy phát thứ hai không giữ cho bận rộn. Khi thấy ba vạch bằng nhau gần 77, hãy chào dung môi một tiếng rồi đi tiếp.

::: figure fig:cnm-reference {fig=a2-06-reference-line width=1}
Hai chỗ không thuộc về nghi phạm nào: vạch của chất chuẩn ở 0, và ba cái răng của dung môi CDCl₃ ở 77. Vạch thấp hơn ở 73,5 là của mẫu. Đoạn quanh số 0 được vẽ cao gấp 20 lần đoạn kia. Số đo: bản ghi 1138 của BMRB, do Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson và John Markley làm, 500 MHz; chúng tôi cắt hai đoạn ra khỏi đường cong.
:::

## Năm vùng và một vùng hẹp {#sec:cnm-zones}

Carbon nào ngồi ở đâu trên cây thước? @fig:cnm-ruler có tấm bản đồ. Nó thô, và người ta cố ý để nó thô. Bạn học được nó trong mười phút, và nó giúp bạn suốt tập này.

::: figure fig:cnm-ruler {fig=a2-06-ruler-of-carbons width=1}
Cây thước của các nguyên tử carbon, mỗi vùng có một hay hai vạch đã đo. Các vùng là quy tắc gần đúng. Carbon có hai láng giềng mạnh có thể ra khỏi vùng của mình.
:::

| Vùng, ppm | Ai ngồi ở đó | Một vạch đã đo |
| --- | --- | --- |
| 0 đến 50 | $\ce{CH3}$, $\ce{CH2}$, $\ce{CH}$ và C của mạch, không mang oxygen; cả nhiều carbon có một liên kết với nitơ | 20,98, $\ce{CH3}$ của 1,4-dimethylbenzene |
| 50 đến 90 | carbon có một liên kết đơn với oxygen; cả C≡C, và một số carbon có một liên kết với nitơ | 73,51, C-OH của linalool |
| 90 đến 110 | carbon có *hai* liên kết đơn với oxygen, như ở các loại đường | 94,83 và 98,64, hai dạng của glucose |
| 100 đến 160 | C=C và vòng benzene; gần 160 nếu mang oxygen; cả C≡N, gần 118 | 128,92 và 134,70, 1,4-dimethylbenzene |
| 160 đến 185 | C=O của ester, acid và amide | 169,53, phenyl ethanoate |
| 185 đến 220 | C=O của aldehyde và ketone | 192,1, hồ sơ 2 ở phần mở đầu |

Các giá trị lấy từ những bản ghi 834, 1138 và 855 của BMRB [@bmrb2026], từ PubChem [@pubchemphenylacetate2026] và từ hồ sơ. Một bảng in cho sinh viên đặt C=O của ketone ở 205 đến 220, của aldehyde ở 190 đến 200, của acid và ester ở 170 đến 185, các vòng ở 125 đến 150, C=C ở 115 đến 140 và $\ce{CH2OH}$ ở 50 đến 65 [@libretextscarbon2026]. Bảng ấy nằm gọn trong các vùng của chúng ta, và các vùng của chúng ta rộng hơn. Chúng tôi để chúng rộng, vì một vùng không được loại oan một nghi phạm trung thực.

Nitơ không có vùng riêng. C≡N đứng giữa các C=C: vạch của $\ce{CH3CN}$ nằm ở 116,86 [@pubchemacetonitrile2026]. C=O của amide đứng cùng C=O của ester và acid. Còn carbon có một liên kết đơn với nitơ thì có thể đứng ở cả hai bên của số 50. Một bảng khác cho amine khoảng từ 10 đến 70 [@rosehulmannmr2011].

Bạn thấy một điều đơn giản trên bản đồ. Electron của một nguyên tử bị kéo về phía oxygen càng nhiều, nguyên tử ấy đứng càng xa về bên trái. Một liên kết đơn với oxygen đưa nó đến 50 hay 90, hai liên kết đơn đưa đến khoảng 100, và một liên kết đôi đưa đến 160 hoặc hơn. Với C=C và các vòng còn có một hiệu ứng thứ hai, và nó có lí do khác. Ở đây chúng tôi không nêu lí do ấy.

Hãy đọc lại phần mở đầu với tấm bản đồ này. Cả hai hồ sơ có một vạch ở 192 hoặc 193: C=O của một aldehyde hay một ketone. Cả hai có bốn vạch giữa 120 và 160: rất có thể là một vòng benzene. Và dưới 50, mỗi bên có hai vạch: những mẩu mạch ngắn. Đó là một vòng (4), một C=O (1), và $D = 5$ đã dùng hết. Bạn còn chưa bắt đầu đếm.

Hãy cẩn thận với chữ "rất có thể". Một vạch ở 130 ppm gạch bỏ mọi nghi phạm không có C=C và không có vòng kiểu này. (Gần 118 thì C≡N cũng có thể đứng đó.) Vạch ấy không nói "benzene".

::: check chk:cnm-zones
@fig:cnm-check-zone có năm vạch. Mỗi vạch lấy từ một hồ sơ khác nhau.

1. Hãy gọi tên vùng của từng vạch, và nói carbon ấy có thể là gì.
2. Một trong năm nguyên tử carbon có một liên kết đôi với oxygen *và* một liên kết đơn với một oxygen thứ hai. Đó là vạch nào?
3. Khi độ chuyển dịch lớn lên, bạn đi về hướng nào trên cây thước?
4. Một danh sách có 77,3; 77,0 và 76,8. Bạn viết gì bên cạnh chúng?
:::

::: figure fig:cnm-check-zone {fig=a2-06-check-zone width=1}
Cho bài tự kiểm tra. Năm vạch từ năm hồ sơ, vẽ trên cùng một cây thước với cùng một chiều cao.
:::
