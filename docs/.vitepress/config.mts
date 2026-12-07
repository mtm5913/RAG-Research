import { defineConfig } from 'vitepress'
export default defineConfig({
 title:'RAG Research', description:'Megan McNeal’s research notebook for source-supported answers: sources, comparisons, learning, and experiments.',
 base:process.env.SITE_BASE || '/RAG-Research/', cleanUrls:false, appearance:false,
 head:[['meta',{name:'theme-color',content:'#e7eff2'}]],
 themeConfig:{siteTitle:'RAG Research',
 nav:[{text:'Overview',link:'/overview'},{text:'Research',link:'/research'},{text:'Sources',link:'/sources'},{text:'Checks',link:'/experiments'},{text:'Details',items:[{text:'Tools & hosting',link:'/tools'},{text:'Source trace',link:'/source-trace'},{text:'Comparison results',link:'/comparisons'},{text:'Evidence archive',link:'/archive'}]}],
 socialLinks:[{icon:'github',link:'https://github.com/mtm5913'}],outline:[2,3],search:{provider:'local'},
 footer:{message:'Source facts, proposed decisions, and observed results are recorded separately.',copyright:'Megan McNeal · RAG research'} }
})
