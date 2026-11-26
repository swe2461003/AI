# Research proposal

## Question
Can an AI-managed QE workflow reproduce graphene's K-point Dirac crossing and a DOS minimum near E_F?

## Study structure
Reference: QE-SSP example; list atom positions, cell, vacuum, PP filename and hash.

## Evidence-based success criteria
- [ ] Original structure and PP are traceable
- [ ] SCF job terminates with JOB DONE and energy is recorded
- [ ] Cutoff/k-grid convergence tables with fixed other settings
- [ ] Band diagram on Γ–K–M–Γ from original QE data
- [ ] DOS on dense uniform mesh from original QE data
- [ ] Report links inputs, outputs, figures, and literature
- [ ] All agent shell executions require researcher approval

## Out of scope
No claim of new material discovery; no artificial bandgap for pristine graphene; no unverified reproduction of experimental ARPES overlay.

## Хэрэгжүүлэх санал

## Асуудал

Quantum ESPRESSO-ийн оролтын файлын зам, нүүрстөрөгчийн pseudopotential эсвэл тооцооллын дараалал зөрвөл ажлыг давтаж шалгахад хүндрэлтэй. Графены электрон бүсийн бүтэц болон төлөвийн нягтыг тооцоолохын өмнө оролт, хувилбар, файлын хэшийг нэг дор баталгаажуулах орчин бэлтгэнэ.

## Хэрэглэгчид

Quantum ESPRESSO сурч буй оюутнууд болон лабораторийн ажлыг шалгах багш.

## User story

Оюутны хувьд би тооцоолол эхлүүлэхээс өмнө оролтын файл, pseudopotential болон программуудын замыг шалгадаг тайлан авахыг хүснэ. Ингэснээр алдааг урьдчилан засаж, орчноо дахин үүсгэж чадна.

## Acceptance criteria

1. Орчны шалгалт Python, Conda, Quantum ESPRESSO, OpenClaw-ийн хувилбар эсвэл ажиллах замыг харуулна. Шаардлагатай програм байхгүй бол нэрийг нь тодорхой мэдээлнэ.
2. SCF, Bands, DOS оролт болон нүүрстөрөгчийн pseudopotential байгаа эсэхийг шалгаж, pseudopotential-ийн SHA-256 хэшийг тайланд бичнэ.
3. Telegram дахь health check нь судалгааны агент хариу өгч байгаа эсэхийг харуулна. Тайланд ботын токен болон бусад нууц утгыг оруулахгүй.
4. Тооцоолол эхлэхээс өмнө судлаач төлөвлөгөөг шалгаж зөвшөөрөх боломжтой байна.

## Хамрах хүрээ

Lab 0-д Windows орчны тохиргоо, эх оролтын файлууд, тусдаа судалгааны агент, Telegram health check болон GitHub репозиторыг бэлтгэнэ. Бодит SCF, Bands ба DOS тооцооллыг дараагийн лабад хийж, үр дүнг тусад нь баримтжуулна.

## Хувийн нэмэлт функц

Оролтын файлын хамаарлыг шалгах жижиг команд нэмнэ. Команд нь SCF, Bands ба DOS оролт дахь prefix болон outdir нийцэж байгаа эсэх, pseudopotential-ийн заасан файл байгаа эсэхийг шалгана. Зөрүү бүрийг файлын нэр, түлхүүрийн хамт харуулна.
