package it.findomestic.calceng.transformer.transformerCalcEng

import it.findomestic.calceng.constants.TableNames._
import it.findomestic.calceng.constants.TestUtils
import it.findomestic.calceng.transformer.transformerCalcEng.factory.TransformerFactory
import it.findomestic.calceng.transformer.utils.CALC_ENG_TRANSFORMER
import it.findomestic.spark_etl.session.{LOCAL_SESSION, SparkSessionConfiguration, SparkSessionFactory}
import org.apache.spark.sql.SparkSession
import org.scalatest.BeforeAndAfterEach
import org.scalatest.funsuite.AnyFunSuite

class CalcEngTransformerTest extends AnyFunSuite with BeforeAndAfterEach {

    var spark: SparkSession = _

    override def beforeEach(): Unit = {
        super.beforeEach()

        spark = SparkSessionFactory.create(
            SparkSessionConfiguration(
                LOCAL_SESSION
            )
        )

        spark.conf.set("spark.sql.shuffle.partitions", "4")

        spark.sparkContext.setCheckpointDir("./tmp")
    }

    override def afterEach(): Unit = {
        try {
            if (spark != null) {
                spark.close()
                spark = null
            }
        } finally {
            super.afterEach()
        }
    }

    test("Tranform test") {

        val tCalcIniSco = TestUtils.getTCalcIniScoTCalcEngTransformer(spark)
        val tClt = TestUtils.getTCltCalcEng(spark)
        val tEveCtr = TestUtils.getTEveCtrCalcEng(spark)
        val tEveFincppr = TestUtils.getTEveFincpprCalcEng(spark)
        val tCtrCanRsch = TestUtils.getTCtrCanRschCalcEng(spark)

        val t_calc_chr = TestUtils.getTCalcChrCalcEng(spark)
        val t_calc_chr_vei = TestUtils.getTCalcCHRVEI(spark)
        val t_calc_chr_cpa = TestUtils.getTCalcCHRCPA(spark)
        val t_calc_chr_dir = TestUtils.getTCalcCHRDIR(spark)
        val t_calc_chr_dis = TestUtils.getTCalcCHRDIS(spark)
        val t_calc_chr_rep_ori = TestUtils.getTCalcCHRRepOri(spark)

        val t_clt_crif_crt = TestUtils.getTCltCrifCRT(spark)
        val t_clt_crif_cc = TestUtils.getTCltCrifCC(spark)

        val tCtrCc = TestUtils.getTCtrCCCalcEng(spark)
        val tCtrCp = TestUtils.getTCtrCPCalcEng(spark)

        val t_calc_cote = TestUtils.getTCalcCote(spark)
        val t_calc_sco_ctr = TestUtils.getTCalcScoCtr(spark)
        val dlk_tech_calendar = TestUtils.getdlkTechCalendarCalcEng(spark)

        val sources = Map(
            T_CALC_INI_SCO -> tCalcIniSco,
            T_CLT -> tClt,
            T_EVE_CTR -> tEveCtr,
            T_EVE_FINCPPR -> tEveFincppr,
            T_CTR_CAN_RSCH -> tCtrCanRsch,
            T_CALC_CHR -> t_calc_chr,
            T_CALC_CHR_VEI -> t_calc_chr_vei,
            T_CALC_CHR_CPA -> t_calc_chr_cpa,
            T_CALC_CHR_DIR -> t_calc_chr_dir,
            T_CALC_CHR_DIS -> t_calc_chr_dis,
            T_CALC_CHR_REP_ORI -> t_calc_chr_rep_ori,
            T_CLT_CRIF_CRT -> t_clt_crif_crt,
            T_CLT_CRIF_CC -> t_clt_crif_cc,
            T_CTR_CC -> tCtrCc,
            T_CTR_CP -> tCtrCp,
            T_CALC_COTE_PD -> t_calc_cote,
            T_CALC_SCO_CTR -> t_calc_sco_ctr,
            DLK_TECH_CALENDAR -> dlk_tech_calendar
        )

        val trans = TransformerFactory.createTransformer(
            CALC_ENG_TRANSFORMER,
            TestUtils.dtRif
        )

        val actual = trans.transform(sources)(T_CALC_SCO_CTR)

        assert(actual.count() === 2)
    }
}
