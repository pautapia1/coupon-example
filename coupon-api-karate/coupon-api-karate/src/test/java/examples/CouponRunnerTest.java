package examples;

import com.intuit.karate.Runner;
import io.qameta.allure.karate.AllureKarate;
import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class CouponRunnerTest {

    @Test
    void testCoupons() {

        var results = Runner.builder()
                .path("classpath:features")
                .hook(new AllureKarate())
                .parallel(1);

        assertEquals(0, results.getFailCount());
    }
}